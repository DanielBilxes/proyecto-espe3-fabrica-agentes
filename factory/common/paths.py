"""Confinamiento de rutas dentro de un proyecto autorizado."""

from pathlib import Path


class PathSecurityError(ValueError):
    """Indica que una ruta intenta escapar del límite autorizado."""


def resolve_within(root: Path, candidate: str | Path, *, must_exist: bool = False) -> Path:
    """Resolver una ruta y exigir que permanezca dentro de ``root``.

    La resolución sigue symlinks, por lo que también detecta enlaces cuyo destino
    se encuentra fuera del proyecto.
    """
    resolved_root = root.resolve(strict=True)
    raw_candidate = Path(candidate)
    joined = raw_candidate if raw_candidate.is_absolute() else resolved_root / raw_candidate

    try:
        resolved_candidate = joined.resolve(strict=must_exist)
        resolved_candidate.relative_to(resolved_root)
    except (FileNotFoundError, OSError) as exc:
        message = f"La ruta no puede resolverse de forma segura: {candidate}"
        raise PathSecurityError(message) from exc
    except ValueError as exc:
        message = f"La ruta escapa del proyecto: {candidate}"
        raise PathSecurityError(message) from exc

    return resolved_candidate
