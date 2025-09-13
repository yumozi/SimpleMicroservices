from __future__ import annotations

from typing import Optional, List
from uuid import UUID, uuid4
from datetime import datetime
from pydantic import BaseModel, Field, EmailStr

from .pet import PetBase

class OwnerBase(BaseModel):
    id: UUID = Field(
        default_factory=uuid4,
        description="Persistent Owner ID (server-generated).",
        json_schema_extra={"example": "550e8400-e29b-41d4-a716-446655440000"},
    )
    first_name: str = Field(
        ...,
        description="Given name.",
        json_schema_extra={"example": "Ada"},
    )
    last_name: str = Field(
        ...,
        description="Family name.",
        json_schema_extra={"example": "Lovelace"},
    )
    email: EmailStr = Field(
        ...,
        description="Primary email address.",
        json_schema_extra={"example": "ada@example.com"},
    )
    phone: Optional[str] = Field(
        None,
        description="Contact phone number in any reasonable format.",
        json_schema_extra={"example": "+1-212-555-0199"},
    )

    # Embed pets (each with persistent ID)
    pets: List[PetBase] = Field(
        default_factory=list,
        description="Pets owned by this owner (each carries a persistent Pet ID).",
        json_schema_extra={
            "example": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "name": "Fluffy",
                    "birth_date": "2002-01-10",
                }
            ]
        },
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "first_name": "Ada",
                    "last_name": "Lovelace",
                    "email": "ada@example.com",
                    "phone": "+1-212-555-0199",
                    "pets": [
                        {
                            "id": "550e8400-e29b-41d4-a716-446655440000",
                            "name": "Fluffy",
                            "birth_date": "2002-01-10",
                        }
                    ],
                }
            ]
        }
    }

class OwnerCreate(OwnerBase):
    """Creation payload for a Owner."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "first_name": "Ada",
                    "last_name": "Lovelace",
                    "email": "ada@example.com",
                    "phone": "+1-212-555-0199",
                    "pets": [
                        {
                            "id": "550e8400-e29b-41d4-a716-446655440000",
                            "name": "Fluffy",
                            "birth_date": "2002-01-10",
                        }
                    ],
                }
            ]
        }
    }

class OwnerUpdate(BaseModel):
    """Partial update for a Owner; supply only fields to change."""
    first_name: Optional[str] = Field(None, json_schema_extra={"example": "Ada"})
    last_name: Optional[str] = Field(None, json_schema_extra={"example": "Lovelace"})
    email: Optional[EmailStr] = Field(None, json_schema_extra={"example": "ada@example.com"})
    phone: Optional[str] = Field(None, json_schema_extra={"example": "+1-212-555-0199"})
    pets: Optional[List[PetBase]] = Field(
        None,
        description="Replace the entire set of pets with this list.",
        json_schema_extra={
            "example": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "name": "Fluffy",
                    "birth_date": "2002-01-10",
                }
            ]
        },
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"first_name": "Ada", "last_name": "Lovelace"},
                {"phone": "+1-212-555-0199"},
                {
                    "pets": [
                        {
                            "id": "550e8400-e29b-41d4-a716-446655440000",
                            "name": "Fluffy",
                            "birth_date": "2002-01-10",
                        }
                    ]
                },
            ]
        }
    }


class OwnerRead(OwnerBase):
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
                    "first_name": "Ada",
                    "last_name": "Lovelace",
                    "email": "ada@example.com",
                    "phone": "+1-212-555-0199",
                    "pets": [
                        {
                            "id": "550e8400-e29b-41d4-a716-446655440000",
                            "name": "Fluffy",
                            "birth_date": "2002-01-10",
                        }
                    ],
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }
