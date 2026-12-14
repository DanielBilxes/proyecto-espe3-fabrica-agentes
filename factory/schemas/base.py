"""Tipos y validadores compartidos por los contratos."""

from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints

Identifier = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=128)]
NonEmptyText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class StrictModel(BaseModel):
    """Modelo inmutable que rechaza toda propiedad no declarada."""

    model_config = ConfigDict(extra="forbid", frozen=True, str_strip_whitespace=True)
