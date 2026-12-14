"""Pruebas del contrato WorkOrder."""

from copy import deepcopy
from typing import Any

import pytest
from pydantic import ValidationError

from factory.schemas.work_order import WorkOrder


def test_valid_order_is_normalized(valid_order_data: dict[str, Any]) -> None:
    valid_order_data["objective"] = "  Objetivo verificable  "
    order = WorkOrder.model_validate(valid_order_data)

    assert order.objective == "Objetivo verificable"
    assert order.expected_outputs == ["README.md"]


def test_extra_property_is_rejected(valid_order_data: dict[str, Any]) -> None:
    valid_order_data["hidden"] = True
    with pytest.raises(ValidationError, match="extra_forbidden"):
        WorkOrder.model_validate(valid_order_data)


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("work_order_id", " "),
        ("schema_version", "1.0"),
        ("work_type", "deploy"),
    ],
)
def test_invalid_top_level_values_are_rejected(
    valid_order_data: dict[str, Any], field: str, value: str
) -> None:
    valid_order_data[field] = value
    with pytest.raises(ValidationError):
        WorkOrder.model_validate(valid_order_data)


def test_scope_contradiction_is_rejected(valid_order_data: dict[str, Any]) -> None:
    valid_order_data["scope"] = {"include": ["CLI"], "exclude": ["cli"]}
    with pytest.raises(ValidationError, match="contradice"):
        WorkOrder.model_validate(valid_order_data)


@pytest.mark.parametrize("path", ["../secret", "/absolute", "C:\\secret", "https://host/x"])
def test_unsafe_input_path_is_rejected(valid_order_data: dict[str, Any], path: str) -> None:
    valid_order_data["inputs"][0]["path"] = path
    with pytest.raises(ValidationError, match="relativa"):
        WorkOrder.model_validate(valid_order_data)


def test_duplicate_inputs_are_rejected(valid_order_data: dict[str, Any]) -> None:
    valid_order_data["inputs"].append(deepcopy(valid_order_data["inputs"][0]))
    with pytest.raises(ValidationError, match="input_id"):
        WorkOrder.model_validate(valid_order_data)


def test_duplicate_outputs_are_rejected(valid_order_data: dict[str, Any]) -> None:
    valid_order_data["expected_outputs"] = ["README.md", "README.md"]
    with pytest.raises(ValidationError, match="outputs"):
        WorkOrder.model_validate(valid_order_data)


@pytest.mark.parametrize(
    ("field", "value"),
    [("max_retries", -1), ("max_cost", -0.1), ("max_latency_seconds", 0)],
)
def test_invalid_budget_is_rejected(
    valid_order_data: dict[str, Any], field: str, value: int | float
) -> None:
    valid_order_data["constraints"][field] = value
    with pytest.raises(ValidationError):
        WorkOrder.model_validate(valid_order_data)


def test_expected_output_is_required(valid_order_data: dict[str, Any]) -> None:
    valid_order_data["expected_outputs"] = []
    with pytest.raises(ValidationError):
        WorkOrder.model_validate(valid_order_data)
