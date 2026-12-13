"""Generate wallet IDs."""

import uuid


def generate_wallet_id() -> str:
    return str(uuid.uuid4())