"""Tests for app/wallet_gen.py."""

import uuid

from app.wallet_gen import generate_wallet_id


def test_generate_wallet_id_returns_string():
    result = generate_wallet_id()
    assert isinstance(result, str)


def test_generate_wallet_id_is_valid_uuid():
    result = generate_wallet_id()
    parsed = uuid.UUID(result)
    assert str(parsed) == result


def test_generate_wallet_id_is_unique():
    first = generate_wallet_id()
    second = generate_wallet_id()
    assert first != second