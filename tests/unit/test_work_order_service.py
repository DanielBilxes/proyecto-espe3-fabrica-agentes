"""Pruebas de carga y validación contextual."""

from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

from factory.services.work_orders import WorkOrderError, WorkOrderService


def test_load_valid_order_and_stable_hash(
    tmp_path: Path,
    valid_order_data: dict[str, Any],
    write_order: Callable[[Path, dict[str, Any]], Path],
) -> None:
    (tmp_path / "spec.md").write_text("source", encoding="utf-8")
    path = write_order(tmp_path, valid_order_data)
    service = WorkOrderService(tmp_path)

    first = service.load(path.name)
    second = service.load(path.name)

    assert first.order.work_order_id == "WO-001"
    assert first.sha256 == second.sha256
    assert len(first.sha256) == 64


def test_load_rejects_malformed_json(tmp_path: Path) -> None:
    path = tmp_path / "bad.json"
    path.write_text("{", encoding="utf-8")

    with pytest.raises(WorkOrderError, match="inválida"):
        WorkOrderService(tmp_path).load(path.name)


def test_load_rejects_non_object_json(tmp_path: Path) -> None:
    path = tmp_path / "list.json"
    path.write_text("[]", encoding="utf-8")

    with pytest.raises(WorkOrderError, match="objeto JSON"):
        WorkOrderService(tmp_path).load(path.name)


def test_load_rejects_large_file(tmp_path: Path) -> None:
    path = tmp_path / "large.json"
    path.write_text("{}", encoding="utf-8")

    with pytest.raises(WorkOrderError, match="tamaño"):
        WorkOrderService(tmp_path, max_bytes=1).load(path.name)


def test_load_rejects_missing_input(
    tmp_path: Path,
    valid_order_data: dict[str, Any],
    write_order: Callable[[Path, dict[str, Any]], Path],
) -> None:
    path = write_order(tmp_path, valid_order_data)

    with pytest.raises(WorkOrderError, match="IN-001"):
        WorkOrderService(tmp_path).load(path.name)


def test_load_rejects_directory_input(
    tmp_path: Path,
    valid_order_data: dict[str, Any],
    write_order: Callable[[Path, dict[str, Any]], Path],
) -> None:
    (tmp_path / "spec.md").mkdir()
    path = write_order(tmp_path, valid_order_data)

    with pytest.raises(WorkOrderError, match="no es un archivo"):
        WorkOrderService(tmp_path).load(path.name)


def test_load_rejects_invalid_schema(
    tmp_path: Path,
    valid_order_data: dict[str, Any],
    write_order: Callable[[Path, dict[str, Any]], Path],
) -> None:
    valid_order_data["unexpected"] = True
    path = write_order(tmp_path, valid_order_data)

    with pytest.raises(WorkOrderError, match="inválida"):
        WorkOrderService(tmp_path).load(path.name)


def test_load_rejects_order_outside_project(tmp_path: Path) -> None:
    with pytest.raises(WorkOrderError, match="inválida"):
        WorkOrderService(tmp_path).load("../outside.json")
