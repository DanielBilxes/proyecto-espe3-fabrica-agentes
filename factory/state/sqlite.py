"""Almacén SQLite transaccional del estado fundacional."""

import sqlite3
from collections.abc import Generator
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path

from pydantic import ConfigDict

from factory.common.hashing import canonical_json
from factory.schemas.base import StrictModel
from factory.services.work_orders import ValidatedWorkOrder

_MIGRATION_1 = """
CREATE TABLE IF NOT EXISTS schema_migrations (
    version INTEGER PRIMARY KEY,
    applied_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS projects (
    project_id TEXT PRIMARY KEY,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS work_orders (
    work_order_id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES projects(project_id),
    sha256 TEXT NOT NULL,
    payload_json TEXT NOT NULL,
    source_path TEXT NOT NULL,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS runs (
    run_id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES projects(project_id),
    work_order_id TEXT NOT NULL REFERENCES work_orders(work_order_id),
    status TEXT NOT NULL,
    created_at TEXT NOT NULL
);
"""


class StateConflictError(RuntimeError):
    """Indica un intento de mutar una entidad histórica."""


class RunRecord(StrictModel):
    """Vista durable mínima de un run."""

    model_config = ConfigDict(extra="forbid", frozen=True, from_attributes=True)

    run_id: str
    project_id: str
    work_order_id: str
    status: str
    created_at: datetime


def _now() -> str:
    return datetime.now(UTC).isoformat()


class SQLiteStateStore:
    """Persiste órdenes y runs sin exponer SQL a capas superiores."""

    def __init__(self, database_path: Path) -> None:
        """Crear un almacén asociado a un archivo SQLite."""
        self._database_path = database_path

    @contextmanager
    def _connect(self) -> Generator[sqlite3.Connection]:
        connection = sqlite3.connect(self._database_path)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        try:
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def initialize(self) -> None:
        """Crear el directorio y aplicar migraciones de forma idempotente."""
        self._database_path.parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as connection:
            connection.executescript(_MIGRATION_1)
            connection.execute(
                "INSERT OR IGNORE INTO schema_migrations(version, applied_at) VALUES (?, ?)",
                (1, _now()),
            )

    def create_run(self, run_id: str, validated: ValidatedWorkOrder) -> RunRecord:
        """Persistir proyecto, orden inmutable y run pendiente."""
        created_at = _now()
        order = validated.order
        payload = canonical_json(order.model_dump(mode="json")).decode()
        with self._connect() as connection:
            connection.execute(
                "INSERT OR IGNORE INTO projects(project_id, created_at) VALUES (?, ?)",
                (order.project_id, created_at),
            )
            existing = connection.execute(
                "SELECT sha256 FROM work_orders WHERE work_order_id = ?",
                (order.work_order_id,),
            ).fetchone()
            if existing is not None and existing["sha256"] != validated.sha256:
                raise StateConflictError("La orden existente tiene un hash diferente")
            connection.execute(
                """
                INSERT OR IGNORE INTO work_orders(
                    work_order_id, project_id, sha256, payload_json, source_path, created_at
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    order.work_order_id,
                    order.project_id,
                    validated.sha256,
                    payload,
                    str(validated.source_path),
                    created_at,
                ),
            )
            try:
                connection.execute(
                    """
                    INSERT INTO runs(run_id, project_id, work_order_id, status, created_at)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (run_id, order.project_id, order.work_order_id, "pending", created_at),
                )
            except sqlite3.IntegrityError as exc:
                raise StateConflictError(f"No se pudo crear el run: {run_id}") from exc
        record = self.get_run(run_id)
        if record is None:  # pragma: no cover - defensa ante fallo del motor
            raise RuntimeError("El run no pudo recuperarse después de persistirlo")
        return record

    def get_run(self, run_id: str) -> RunRecord | None:
        """Recuperar un run por ID."""
        with self._connect() as connection:
            row = connection.execute(
                """
                SELECT run_id, project_id, work_order_id, status, created_at
                FROM runs WHERE run_id = ?
                """,
                (run_id,),
            ).fetchone()
        return None if row is None else RunRecord.model_validate(dict(row))

    def list_runs(self) -> list[RunRecord]:
        """Listar runs del más reciente al más antiguo."""
        with self._connect() as connection:
            rows = connection.execute(
                """
                SELECT run_id, project_id, work_order_id, status, created_at
                FROM runs ORDER BY created_at DESC, run_id DESC
                """
            ).fetchall()
        return [RunRecord.model_validate(dict(row)) for row in rows]
