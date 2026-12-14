"""Pruebas de eventos JSONL."""

import json
import logging
from pathlib import Path

from factory.logging import configure_logging


def test_configure_logging_writes_parseable_json(tmp_path: Path) -> None:
    log_path = tmp_path / ".factory" / "log.jsonl"
    logger = configure_logging(log_path)

    logger.info("test.event", run_id="RUN-1")
    for handler in logging.getLogger("factory").handlers:
        handler.flush()

    event = json.loads(log_path.read_text(encoding="utf-8").strip())
    assert event["event"] == "test.event"
    assert event["level"] == "info"
    assert event["run_id"] == "RUN-1"
    assert event["timestamp"].endswith("Z")
