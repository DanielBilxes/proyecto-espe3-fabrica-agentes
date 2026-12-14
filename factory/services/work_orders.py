"""Carga y validación contextual de órdenes de trabajo."""

import json
from dataclasses import dataclass
from pathlib import Path

from pydantic import ValidationError

from factory.common.hashing import sha256_json
from factory.common.paths import PathSecurityError, resolve_within
from factory.schemas.work_order import WorkOrder


class WorkOrderError(ValueError):
    """Error seguro y presentable durante la carga de una orden."""


@dataclass(frozen=True, slots=True)
class ValidatedWorkOrder:
    """Orden validada junto con su identidad y procedencia."""

    order: WorkOrder
    sha256: str
    source_path: Path


class WorkOrderService:
    """Valida contenido, rutas e inputs antes de crear estado."""

    def __init__(self, project_root: Path, *, max_bytes: int = 1_048_576) -> None:
        """Crear el servicio dentro de un proyecto existente."""
        self._project_root = project_root.resolve(strict=True)
        self._max_bytes = max_bytes

    def load(self, path: str | Path) -> ValidatedWorkOrder:
        """Cargar una orden JSON local y devolver su hash normalizado."""
        try:
            source_path = resolve_within(self._project_root, path, must_exist=True)
            if source_path.stat().st_size > self._max_bytes:
                raise WorkOrderError("La orden supera el tamaño máximo permitido")
            raw = json.loads(source_path.read_text(encoding="utf-8"))
            if not isinstance(raw, dict):
                raise WorkOrderError("La raíz de la orden debe ser un objeto JSON")
            order = WorkOrder.model_validate(raw)
            self._validate_inputs(order)
        except WorkOrderError:
            raise
        except (json.JSONDecodeError, OSError, PathSecurityError, ValidationError) as exc:
            raise WorkOrderError(f"Orden de trabajo inválida: {exc}") from exc

        normalized = order.model_dump(mode="json")
        return ValidatedWorkOrder(
            order=order,
            sha256=sha256_json(normalized),
            source_path=source_path,
        )

    def _validate_inputs(self, order: WorkOrder) -> None:
        for item in order.inputs:
            try:
                path = resolve_within(self._project_root, item.path, must_exist=True)
            except PathSecurityError as exc:
                raise WorkOrderError(f"Input no disponible o inseguro: {item.input_id}") from exc
            if not path.is_file():
                raise WorkOrderError(f"El input no es un archivo: {item.input_id}")
