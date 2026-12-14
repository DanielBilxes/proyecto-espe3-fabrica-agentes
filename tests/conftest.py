"""Fixtures compartidos de pruebas."""

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest


def make_work_order(input_path: str = "spec.md") -> dict[str, Any]:
    """Crear una orden válida modificable por cada prueba."""
    return {
        "schema_version": "2.0",
        "work_order_id": "WO-001",
        "project_id": "PROJECT-001",
        "objective": "Construir una base verificable",
        "work_type": "implementation",
        "scope": {"include": ["CLI"], "exclude": ["deploy"]},
        "inputs": [
            {
                "input_id": "IN-001",
                "path": input_path,
                "trust": "trusted",
                "classification": "internal",
            }
        ],
        "constraints": {
            "network": "deny_by_default",
            "sandbox_required": True,
            "dry_run": False,
            "risk_level": "low",
            "max_retries": 2,
            "max_cost": 0,
            "max_latency_seconds": 60,
        },
        "expected_outputs": ["README.md"],
        "approval_required_for": ["deploy", "merge"],
    }


@pytest.fixture
def valid_order_data() -> dict[str, Any]:
    """Orden mínima válida."""
    return make_work_order()


@pytest.fixture
def write_order() -> Callable[[Path, dict[str, Any]], Path]:
    """Escribir una orden UTF-8 dentro de un directorio temporal."""

    def _write(root: Path, data: dict[str, Any]) -> Path:
        path = root / "work_order.json"
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        return path

    return _write
