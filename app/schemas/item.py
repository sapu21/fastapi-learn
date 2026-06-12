"""Pydantic schemas — the SHAPE of data going in and out of the API.

These define your API contract. They have nothing to do with how data is
stored — only how it looks over HTTP. Keeping them separate lets you change
your database without changing your API, and vice versa.
"""

from pydantic import BaseModel, Field


# What the client must SEND to create an item (no id — the server assigns it).
class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    price: float = Field(gt=0, description="Must be greater than zero")
    quantity: int = Field(default=1, ge=0, description="Units available")
    in_stock: bool = True


# Fields a client may update (all optional — partial updates).
class ItemUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=50)
    price: float | None = Field(default=None, gt=0)
    quantity: int | None = Field(default=None, ge=0)
    in_stock: bool | None = None


# What the API SENDS BACK (includes the server-assigned id).
class ItemRead(BaseModel):
    id: int
    name: str
    price: float
    quantity: int
    in_stock: bool
