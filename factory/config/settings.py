"""Configuración local con defaults de denegación."""

from dataclasses import dataclass
from pathlib import Path
from typing import Annotated, Self

from pydantic import Field, field_validator

from factory.common.paths import resolve_within
from factory.schemas.base import StrictModel


@dataclass(frozen=True, slots=True)
class ResolvedSettings:
    """Rutas absolutas comprobadas de la configuración."""

    project_root: Path
    data_dir: Path
    database_path: Path
    log_path: Path
    max_work_order_bytes: int


class FactorySettings(StrictModel):
    """Configuración declarativa del Incremento 1."""

    project_root: Path
    data_dir: Path = Path(".factory")
    database_name: str = "factory.db"
    log_name: str = "log.jsonl"
    max_work_order_bytes: Annotated[int, Field(gt=0)] = 1_048_576
    network_enabled: bool = False

    @field_validator("data_dir")
    @classmethod
    def data_dir_is_relative(cls, value: Path) -> Path:
        """Rechazar directorios de datos fuera del proyecto."""
        if value.is_absolute() or ".." in value.parts:
            raise ValueError("data_dir debe ser relativo al proyecto")
        return value

    @field_validator("database_name", "log_name")
    @classmethod
    def filename_has_no_path(cls, value: str) -> str:
        """Impedir que un nombre configure rutas indirectamente."""
        if not value or Path(value).name != value:
            raise ValueError("Se esperaba solo un nombre de archivo")
        return value

    @field_validator("network_enabled")
    @classmethod
    def network_is_denied(cls, value: bool) -> bool:
        """Mantener la red denegada durante el Incremento 1."""
        if value:
            raise ValueError("La red está denegada en el Incremento 1")
        return value

    def resolve(self) -> ResolvedSettings:
        """Resolver y comprobar todas las rutas configuradas."""
        root = self.project_root.resolve(strict=True)
        data_dir = resolve_within(root, self.data_dir)
        return ResolvedSettings(
            project_root=root,
            data_dir=data_dir,
            database_path=data_dir / self.database_name,
            log_path=data_dir / self.log_name,
            max_work_order_bytes=self.max_work_order_bytes,
        )

    @classmethod
    def for_project(cls, project_root: Path) -> Self:
        """Construir los defaults seguros para un proyecto."""
        return cls(project_root=project_root)
