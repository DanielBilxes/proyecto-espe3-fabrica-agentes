"""Comandos fundacionales de la Fábrica ARNES/SDD."""

import json
from pathlib import Path
from typing import Annotated

import typer

from factory import __version__
from factory.config import FactorySettings
from factory.logging import configure_logging
from factory.services import WorkOrderError, WorkOrderService
from factory.state import SQLiteStateStore

app = typer.Typer(
    name="factory",
    help="Fábrica ARNES/SDD local (Incremento 1).",
    no_args_is_help=True,
)


def _json_output(value: object) -> None:
    typer.echo(json.dumps(value, ensure_ascii=False, sort_keys=True))


@app.callback(invoke_without_command=True)
def version_callback(
    version: Annotated[
        bool | None,
        typer.Option("--version", help="Mostrar versión y salir.", is_eager=True),
    ] = None,
) -> None:
    """Inicializar la CLI."""
    if version:
        typer.echo(__version__)
        raise typer.Exit


@app.command("init")
def init_command() -> None:
    """Inicializar almacenamiento y logging dentro de `.factory`."""
    settings = FactorySettings.for_project(Path.cwd()).resolve()
    store = SQLiteStateStore(settings.database_path)
    store.initialize()
    logger = configure_logging(settings.log_path)
    logger.info("factory.initialized", database=str(settings.database_path))
    _json_output(
        {
            "database": str(settings.database_path),
            "log": str(settings.log_path),
            "status": "initialized",
        }
    )


@app.command("validate-work-order")
def validate_work_order(
    path: Annotated[Path, typer.Argument(help="Ruta JSON relativa al proyecto.")],
) -> None:
    """Validar una orden local y calcular su hash normalizado."""
    settings = FactorySettings.for_project(Path.cwd()).resolve()
    logger = configure_logging(settings.log_path)
    service = WorkOrderService(
        settings.project_root,
        max_bytes=settings.max_work_order_bytes,
    )
    try:
        validated = service.load(path)
    except WorkOrderError as exc:
        logger.warning("work_order.rejected", path=str(path), reason=str(exc))
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2) from exc
    logger.info(
        "work_order.validated",
        project_id=validated.order.project_id,
        sha256=validated.sha256,
        work_order_id=validated.order.work_order_id,
    )
    _json_output(
        {
            "project_id": validated.order.project_id,
            "sha256": validated.sha256,
            "status": "valid",
            "work_order_id": validated.order.work_order_id,
        }
    )


def main() -> None:
    """Ejecutar la aplicación Typer."""
    app()
