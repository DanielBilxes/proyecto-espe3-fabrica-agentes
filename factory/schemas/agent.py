"""Contratos versionados de agentes, herramientas, skills y resultados."""

from typing import Annotated

from pydantic import Field, JsonValue

from factory.schemas.base import Identifier, NonEmptyText, StrictModel
from factory.schemas.cycle import CycleStatus


class AgentBudget(StrictModel):
    """Límites de ejecución declarados por agente."""

    max_tool_calls: Annotated[int, Field(ge=0)]
    max_seconds: Annotated[int, Field(gt=0)]


class AgentSpec(StrictModel):
    """Especificación inmutable de un agente."""

    agent_id: Identifier
    version: NonEmptyText
    responsibility: NonEmptyText
    allowed_tools: list[Identifier]
    forbidden_actions: list[NonEmptyText]
    budget: AgentBudget
    required_gates: list[NonEmptyText]


class ToolSpec(StrictModel):
    """Especificación declarativa de una herramienta."""

    tool_id: Identifier
    version: NonEmptyText
    purpose: NonEmptyText
    permissions: list[NonEmptyText]
    side_effects: list[NonEmptyText]
    network: bool
    sandbox_required: bool
    timeout_seconds: Annotated[int, Field(gt=0)]
    max_retries: Annotated[int, Field(ge=0)]
    input_schema: dict[str, JsonValue]
    output_schema: dict[str, JsonValue]


class SkillSpec(StrictModel):
    """Especificación de una capacidad determinista reutilizable."""

    skill_id: Identifier
    version: NonEmptyText
    tool_id: Identifier
    deterministic: bool
    cacheable: bool
    required_gates: list[NonEmptyText]


class Consumption(StrictModel):
    """Consumo real informado por una ejecución."""

    tool_calls: Annotated[int, Field(ge=0)]
    duration_ms: Annotated[int, Field(ge=0)]


class AgentResult(StrictModel):
    """Resultado validado de una futura ejecución mediante arnés."""

    run_id: Identifier
    cycle_id: Identifier
    agent_id: Identifier
    status: CycleStatus
    output: dict[str, JsonValue]
    validation_report: dict[str, JsonValue]
    artifact_hashes: dict[str, str]
    log_references: list[str]
    consumption: Consumption
