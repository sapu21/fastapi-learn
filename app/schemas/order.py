"""Schemas for the "buy now" flow — the shape of order data."""

from enum import Enum

from pydantic import BaseModel, Field


# The THREE payment options. Using an Enum means FastAPI will only accept
# these exact values and will render them as a dropdown in /docs.
class PaymentMethod(str, Enum):
    card = "card"
    upi = "upi"
    net_banking = "net_banking"


# What the buyer SENDS: how they want to pay, and an optional coupon.
class OrderCreate(BaseModel):
    payment_method: PaymentMethod
    coupon_code: str | None = Field(default=None, max_length=20)


# What we SEND BACK after a successful purchase — a full receipt.
class OrderRead(BaseModel):
    id: int
    item_id: int
    item_name: str
    original_price: float
    discount_percent: float
    final_price: float
    coupon_code: str | None
    payment_method: PaymentMethod
    status: str
