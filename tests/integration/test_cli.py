"""Pruebas de integración de la CLI fundacional."""

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

from typer.testing import CliRunner

from factory.cli.app import app

runner = CliRunner()


def test_version() -> None:
    result = runner.invoke(app, ["--version"])

    assert result.exit_code == 0
    assert result.stdout.strip() == "2.0.0"


def test_init_creates_database_and_log(tmp_path: Path, monkeypatch: Any) -> None:
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["init"])

    assert result.exit_code == 0
    output = json.loads(result.stdout)
    assert output["status"] == "initialized"
    assert (tmp_path / ".factory" / "factory.db").is_file()
    assert (tmp_path / ".factory" / "log.jsonl").is_file()


def test_validate_work_order_success(
    tmp_path: Path,
    monkeypatch: Any,
    valid_order_data: dict[str, Any],
    write_order: Callable[[Path, dict[str, Any]], Path],
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "spec.md").write_text("source", encoding="utf-8")
    path = write_order(tmp_path, valid_order_data)

    result = runner.invoke(app, ["validate-work-order", path.name])

    assert result.exit_code == 0
    output = json.loads(result.stdout)
    assert output["status"] == "valid"
    assert len(output["sha256"]) == 64


def test_validate_work_order_failure(tmp_path: Path, monkeypatch: Any) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "bad.json").write_text("{}", encoding="utf-8")

    result = runner.invoke(app, ["validate-work-order", "bad.json"])

    assert result.exit_code == 2
    assert "Orden de trabajo inválida" in result.stderr
