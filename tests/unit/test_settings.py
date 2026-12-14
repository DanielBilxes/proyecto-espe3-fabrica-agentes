"""Pruebas de configuración segura."""

from pathlib import Path

import pytest
from pydantic import ValidationError

from factory.config import FactorySettings


def test_defaults_resolve_inside_project(tmp_path: Path) -> None:
    settings = FactorySettings.for_project(tmp_path).resolve()

    assert settings.data_dir == tmp_path / ".factory"
    assert settings.database_path == tmp_path / ".factory" / "factory.db"
    assert settings.log_path == tmp_path / ".factory" / "log.jsonl"


@pytest.mark.parametrize(
    "overrides",
    [
        {"data_dir": Path("../outside")},
        {"database_name": "nested/db.sqlite"},
        {"log_name": ""},
        {"network_enabled": True},
        {"max_work_order_bytes": 0},
        {"unknown": True},
    ],
)
def test_unsafe_or_unknown_settings_are_rejected(
    tmp_path: Path, overrides: dict[str, object]
) -> None:
    with pytest.raises(ValidationError):
        FactorySettings(project_root=tmp_path, **overrides)
