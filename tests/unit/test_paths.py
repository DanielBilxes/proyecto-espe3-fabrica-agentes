"""Pruebas de confinamiento de filesystem."""

from pathlib import Path

import pytest

from factory.common.paths import PathSecurityError, resolve_within


def test_resolve_existing_file_inside_root(tmp_path: Path) -> None:
    target = tmp_path / "inside.txt"
    target.write_text("ok", encoding="utf-8")

    assert resolve_within(tmp_path, "inside.txt", must_exist=True) == target.resolve()


def test_resolve_allows_future_path_inside_root(tmp_path: Path) -> None:
    assert resolve_within(tmp_path, "new/file.txt") == (tmp_path / "new/file.txt").resolve()


@pytest.mark.parametrize("candidate", ["../escape.txt", "../../escape.txt"])
def test_resolve_rejects_traversal(tmp_path: Path, candidate: str) -> None:
    with pytest.raises(PathSecurityError, match="escapa"):
        resolve_within(tmp_path, candidate)


def test_resolve_rejects_missing_required_path(tmp_path: Path) -> None:
    with pytest.raises(PathSecurityError, match="no puede resolverse"):
        resolve_within(tmp_path, "missing.txt", must_exist=True)


def test_resolve_rejects_external_absolute_path(tmp_path: Path) -> None:
    outside = tmp_path.parent / "outside.txt"
    with pytest.raises(PathSecurityError, match="escapa"):
        resolve_within(tmp_path, outside)


def test_resolve_rejects_symlink_escape(tmp_path: Path) -> None:
    """Comprobar symlinks cuando el host permite crearlos."""
    outside = tmp_path.parent / "outside.txt"
    outside.write_text("outside", encoding="utf-8")
    try:
        (tmp_path / "link.txt").symlink_to(outside)
    except OSError as exc:
        pytest.skip(f"El host no permite crear el symlink de prueba: {exc}")

    with pytest.raises(PathSecurityError, match="escapa"):
        resolve_within(tmp_path, "link.txt", must_exist=True)
