from __future__ import annotations

from typing import Optional
from uuid import UUID, uuid4
from datetime import date, datetime
from pydantic import BaseModel, Field

class PetBase(BaseModel):
    id: UUID = Field(
        default_factory=uuid4,
        description="Persistent Pet ID (server-generated).",
        json_schema_extra={"example": "550e8400-e29b-41d4-a716-446655440000"},
    )
    name: str = Field(
        ...,
        description="Pet name.",
        json_schema_extra={"example": "Fluffy"},
    )
    birth_date: Optional[date] = Field(
        None,
        description="Date of birth (YYYY-MM-DD).",
        json_schema_extra={"example": "2002-01-10"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "name": "Fluffy",
                    "birth_date": "2002-01-10",
                }
            ]
        }
    }


class PetCreate(PetBase):
    """Creation payload for a Pet."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Fluffy",
                    "birth_date": "2002-01-10",
                }
            ]
        }
    }


class PetUpdate(BaseModel):
    """Partial update for a Pet; supply only fields to change."""
    name: Optional[str] = Field(None, json_schema_extra={"example": "Fluffy"})
    birth_date: Optional[date] = Field(None, json_schema_extra={"example": "2002-01-10"})

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"name": "Fluffy"},
                {"birth_date": "2002-01-10"},
            ]
        }
    }


class PetRead(PetBase):
    """Server representation returned to clients."""
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Creation timestamp (UTC).",
        json_schema_extra={"example": "2025-01-15T10:20:30Z"},
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp (UTC).",
        json_schema_extra={"example": "2025-01-16T12:00:00Z"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "name": "Fluffy",
                    "birth_date": "2002-01-10",
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }
