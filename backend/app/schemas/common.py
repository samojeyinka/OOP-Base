from typing import Generic, TypeVar

from pydantic import BaseModel, Field

TItem = TypeVar('TItem')


class ErrorDetail(BaseModel):
    field: str | None = None
    message: str


class ErrorResponse(BaseModel):
    detail: str
    code: str
    errors: list[ErrorDetail] = Field(default_factory=list)


class MessageResponse(BaseModel):
    message: str


class PaginatedResponse(BaseModel, Generic[TItem]):
    items: list[TItem]
    total: int = Field(ge=0)
    page: int = Field(ge=1)
    page_size: int = Field(ge=1, le=100)
