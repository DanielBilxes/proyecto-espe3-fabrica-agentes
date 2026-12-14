"""Pruebas del almacén SQLite."""

import sqlite3
from collections.abc import Callable
from contextlib import closing
from pathlib import Path
from typing import Any

import pytest

from factory.services.work_orders import ValidatedWorkOrder, WorkOrderService
from factory.state import SQLiteStateStore, StateConflictError


def _validated_order(
    tmp_path: Path,
    valid_order_data: dict[str, Any],
    write_order: Callable[[Path, dict[str, Any]], Path],
) -> ValidatedWorkOrder:
    (tmp_path / "spec.md").write_text("source", encoding="utf-8")
    path = write_order(tmp_path, valid_order_data)
    return WorkOrderService(tmp_path).load(path.name)


def test_initialize_is_idempotent_and_enables_schema(tmp_path: Path) -> None:
    database = tmp_path / ".factory" / "factory.db"
    store = SQLiteStateStore(database)
    store.initialize()
    store.initialize()

    with closing(sqlite3.connect(database)) as connection:
        assert connection.execute("SELECT COUNT(*) FROM schema_migrations").fetchone() == (1,)
        tables = {
            row[0]
            for row in connection.execute("SELECT name FROM sqlite_master WHERE type='table'")
        }
    assert {"projects", "work_orders", "runs"} <= tables


def test_create_get_and_list_run(
    tmp_path: Path,
    valid_order_data: dict[str, Any],
    write_order: Callable[[Path, dict[str, Any]], Path],
) -> None:
    store = SQLiteStateStore(tmp_path / "factory.db")
    store.initialize()
    validated = _validated_order(tmp_path, valid_order_data, write_order)

    created = store.create_run("RUN-001", validated)

    assert created.status == "pending"
    assert store.get_run("RUN-001") == created
    assert store.get_run("UNKNOWN") is None
    assert store.list_runs() == [created]


def test_duplicate_run_is_rejected_and_rolled_back(
    tmp_path: Path,
    valid_order_data: dict[str, Any],
    write_order: Callable[[Path, dict[str, Any]], Path],
) -> None:
    store = SQLiteStateStore(tmp_path / "factory.db")
    store.initialize()
    validated = _validated_order(tmp_path, valid_order_data, write_order)
    store.create_run("RUN-001", validated)

    with pytest.raises(StateConflictError, match="RUN-001"):
        store.create_run("RUN-001", validated)

    assert len(store.list_runs()) == 1


def test_changed_order_with_same_id_is_rejected(
    tmp_path: Path,
    valid_order_data: dict[str, Any],
    write_order: Callable[[Path, dict[str, Any]], Path],
) -> None:
    store = SQLiteStateStore(tmp_path / "factory.db")
    store.initialize()
    original = _validated_order(tmp_path, valid_order_data, write_order)
    store.create_run("RUN-001", original)
    changed = ValidatedWorkOrder(
        order=original.order,
        sha256="0" * 64,
        source_path=original.source_path,
    )

    with pytest.raises(StateConflictError, match="hash"):
        store.create_run("RUN-002", changed)

    assert store.get_run("RUN-002") is None
