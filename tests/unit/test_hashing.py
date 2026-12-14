"""Pruebas de serialización e identidad."""

import pytest

from factory.common.hashing import canonical_json, sha256_json


def test_canonical_json_is_order_independent_and_utf8() -> None:
    left = {"z": 1, "á": [True, None]}
    right = {"á": [True, None], "z": 1}

    assert canonical_json(left) == canonical_json(right)
    assert b" " not in canonical_json(left)
    assert sha256_json(left) == sha256_json(right)


def test_canonical_json_rejects_nan() -> None:
    with pytest.raises(ValueError):
        canonical_json({"invalid": float("nan")})
