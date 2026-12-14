"""Configuración central de structlog sobre logging estándar."""

import logging
from pathlib import Path
from typing import cast

import structlog
from structlog.stdlib import BoundLogger


def configure_logging(log_path: Path, *, level: int = logging.INFO) -> BoundLogger:
    """Configurar un único destino JSONL y devolver un logger enlazado."""
    log_path.parent.mkdir(parents=True, exist_ok=True)
    handler = logging.FileHandler(log_path, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(message)s"))

    root_logger = logging.getLogger("factory")
    root_logger.handlers.clear()
    root_logger.addHandler(handler)
    root_logger.setLevel(level)
    root_logger.propagate = False

    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,
            structlog.stdlib.add_log_level,
            structlog.processors.TimeStamper(fmt="iso", utc=True),
            structlog.processors.JSONRenderer(sort_keys=True),
        ],
        wrapper_class=structlog.stdlib.BoundLogger,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=False,
    )
    return cast("BoundLogger", structlog.get_logger("factory"))
