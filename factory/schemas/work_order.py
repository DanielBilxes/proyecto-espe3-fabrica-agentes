"""Contrato estricto de una orden de trabajo."""

from enum import StrEnum
from pathlib import PurePosixPath
from typing import Annotated, Self

from pydantic import Field, field_validator, model_validator

from factory.schemas.base import Identifier, NonEmptyText, StrictModel


class WorkType(StrEnum):
    """Tipos de trabajo reconocidos por la fábrica."""

    ANALYSIS = "analysis"
    IMPLEMENTATION = "implementation"
    PLANNING = "planning"
    TESTING = "testing"
    DOCUMENTATION = "documentation"


class TrustLevel(StrEnum):
    """Nivel de confianza declarado para un input."""

    TRUSTED = "trusted"
    UNTRUSTED = "untrusted"


class Classification(StrEnum):
    """Clasificación de información soportada en modo local."""

    PUBLIC = "public"
    INTERNAL = "internal"
    CONFIDENTIAL = "confidential"


class NetworkPolicy(StrEnum):
    """Políticas de red aceptadas por el MVP."""

    DENY_BY_DEFAULT = "deny_by_default"


class RiskLevel(StrEnum):
    """Riesgo declarado de una orden."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class SensitiveAction(StrEnum):
    """Acciones que exigen aprobación humana."""

    DEPLOY = "deploy"
    MERGE = "merge"
    SECRET_ACCESS = "secret_access"
    EXTERNAL_WRITE = "external_write"
    DATABASE_WRITE = "database_write"
    INFRASTRUCTURE_CHANGE = "infrastructure_change"
    COST_INCREASE = "cost_increase"


def _relative_project_path(value: str) -> str:
    normalized = value.strip()
    path = PurePosixPath(normalized)
    if (
        not normalized
        or "\\" in normalized
        or "://" in normalized
        or path.is_absolute()
        or ".." in path.parts
    ):
        raise ValueError("La ruta debe ser relativa, local y permanecer dentro del proyecto")
    return path.as_posix()


class WorkScope(StrictModel):
    """Inclusiones y exclusiones explícitas."""

    include: list[NonEmptyText]
    exclude: list[NonEmptyText]

    @model_validator(mode="after")
    def reject_contradictions(self) -> Self:
        """Rechazar elementos presentes en ambos lados del alcance."""
        included = {item.casefold() for item in self.include}
        excluded = {item.casefold() for item in self.exclude}
        contradiction = sorted(included & excluded)
        if contradiction:
            raise ValueError(f"El alcance se contradice en: {', '.join(contradiction)}")
        return self


class WorkInput(StrictModel):
    """Input local autorizado de una orden."""

    input_id: Identifier
    path: str
    trust: TrustLevel
    classification: Classification

    @field_validator("path")
    @classmethod
    def path_is_relative(cls, value: str) -> str:
        """Normalizar una ruta de input local."""
        return _relative_project_path(value)


class WorkConstraints(StrictModel):
    """Límites operativos de una orden."""

    network: NetworkPolicy
    sandbox_required: bool
    dry_run: bool
    risk_level: RiskLevel
    max_retries: Annotated[int, Field(ge=0)]
    max_cost: Annotated[float, Field(ge=0)]
    max_latency_seconds: Annotated[int, Field(gt=0)]


class WorkOrder(StrictModel):
    """Orden de trabajo normalizada y verificable."""

    schema_version: Annotated[str, Field(pattern=r"^2\.0$")]
    work_order_id: Identifier
    project_id: Identifier
    objective: NonEmptyText
    work_type: WorkType
    scope: WorkScope
    inputs: list[WorkInput]
    constraints: WorkConstraints
    expected_outputs: Annotated[list[str], Field(min_length=1)]
    approval_required_for: list[SensitiveAction]

    @field_validator("expected_outputs")
    @classmethod
    def outputs_are_relative_and_unique(cls, values: list[str]) -> list[str]:
        """Normalizar outputs y exigir unicidad."""
        normalized = [_relative_project_path(value) for value in values]
        if len(normalized) != len(set(normalized)):
            raise ValueError("Los outputs esperados no pueden repetirse")
        return normalized

    @model_validator(mode="after")
    def identifiers_are_unique(self) -> Self:
        """Exigir IDs únicos dentro de la orden."""
        input_ids = [item.input_id for item in self.inputs]
        if len(input_ids) != len(set(input_ids)):
            raise ValueError("Los input_id no pueden repetirse")
        return self
