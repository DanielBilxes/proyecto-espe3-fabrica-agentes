"""Contrato de estado del ciclo SDD."""

from enum import StrEnum

from pydantic import JsonValue

from factory.schemas.base import Identifier, StrictModel


class CyclePhase(StrEnum):
    """Fases del ciclo SDD."""

    INTAKE = "INTAKE"
    SPECIFY = "SPECIFY"
    CLARIFY = "CLARIFY"
    CHECKLIST = "CHECKLIST"
    CONTEXT = "CONTEXT"
    PLAN = "PLAN"
    PLAN_VALIDATION = "PLAN_VALIDATION"
    TASKS = "TASKS"
    ANALYZE = "ANALYZE"
    IMPLEMENT = "IMPLEMENT"
    VALIDATE = "VALIDATE"
    HUMAN_GATE = "HUMAN_GATE"
    OBSERVE = "OBSERVE"
    CLOSE = "CLOSE"


class CycleStatus(StrEnum):
    """Estados intermedios y finales de un ciclo."""

    PENDING = "pending"
    RUNNING = "running"
    BLOCKED = "blocked"
    VALIDATING = "validating"
    WAITING_APPROVAL = "waiting_approval"
    COMPLETE = "complete"
    NEEDS_USER_INPUT = "needs_user_input"
    NOT_ANSWERABLE = "not_answerable"
    ERROR = "error"


class CycleState(StrictModel):
    """Snapshot durable de un ciclo."""

    run_id: Identifier
    cycle_id: Identifier
    task_id: Identifier
    project_id: Identifier
    phase: CyclePhase
    status: CycleStatus
    input_hash: str
    spec_hash: str
    artifact_hashes: dict[str, str]
    policy_version: str
    tool_registry_version: str
    agent_registry_version: str
    memory_version: str
    evidence: list[JsonValue]
    outputs: list[JsonValue]
    incidents: list[JsonValue]
    budget: dict[str, JsonValue]
    approval: JsonValue | None
