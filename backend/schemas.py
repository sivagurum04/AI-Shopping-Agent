from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID


class ShoppingPreferences(BaseModel):

    category: Optional[str] = None
    brand: Optional[str] = None

    model: Optional[str] = None

    min_price: Optional[float] = Field(
        default=None, ge=0
    )

    max_price: Optional[float] = Field(
        default=None, ge=0
    )

    features: list[str] = Field(default_factory=list)

    use_case: Optional[str] = None


class ChatRequest(BaseModel):

    message: str = Field(
        min_length=1,
        max_length=2000
    )

    thread_id: UUID
class RenameChatRequest(BaseModel):

    title: str = Field(
        min_length=1,
        max_length=100
    )