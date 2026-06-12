"""Routes for the "buy now" flow — thin HTTP layer, no logic."""

from fastapi import APIRouter, HTTPException, status

from app.schemas.order import OrderCreate, OrderRead, PaymentMethod
from app.services.order_service import order_service

router = APIRouter(tags=["orders"])


# Let the user SEE the three payment options before buying.
@router.get("/payment-options")
def payment_options():
    return {"payment_options": [method.value for method in PaymentMethod]}


# The buy-now endpoint. item_id comes from the URL path.
@router.post(
    "/items/{item_id}/buy",
    response_model=OrderRead,
    status_code=status.HTTP_201_CREATED,
)
def buy_now(item_id: int, payload: OrderCreate):
    try:
        return order_service.buy_now(item_id, payload)
    except LookupError as e:           # item doesn't exist
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:            # out of stock / bad coupon
        raise HTTPException(status_code=400, detail=str(e))


# See all orders that have been placed (stored separately from items).
@router.get("/orders", response_model=list[OrderRead])
def list_orders():
    return order_service.list_orders()
