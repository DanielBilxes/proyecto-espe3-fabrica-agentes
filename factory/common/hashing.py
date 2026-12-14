"""Serialización canónica y hashing reproducible."""

import hashlib
import json

from pydantic import JsonValue


def canonical_json(value: JsonValue) -> bytes:
    """Serializar un valor JSON sin espacios y con claves ordenadas."""
    return json.dumps(
        value,
        ensure_ascii=False,
        allow_nan=False,
        separators=(",", ":"),
        sort_keys=True,
    ).encode()


def sha256_json(value: JsonValue) -> str:
    """Calcular SHA-256 hexadecimal sobre JSON canónico."""
    return hashlib.sha256(canonical_json(value)).hexdigest()
