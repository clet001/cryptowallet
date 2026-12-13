"""Project request and response schemas."""

# Default account schemas are supplied by the framework.
from lenapi.authentication import UserPublic, UserRegistration

from pydantic import BaseModel, ConfigDict, Field


class WalletCreate(BaseModel):
    label: str | None = Field(default=None, max_length=120)


class WalletOutput(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    wallet_id: str
    label: str | None