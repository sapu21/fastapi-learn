"""Business logic for buying an item — the brain of the "buy now" feature.

Flow:
  1. Find the item (404 if it doesn't exist)
  2. Check it's in stock (reject if not)
  3. Apply the coupon discount if a valid code was given
  4. Record the order in the SEPARATE order store
"""

from app.db.order_repository import order_repository
from app.db.repository import item_repository
from app.schemas.order import OrderCreate

# Coupon rules live in one place. code -> discount percent.
# Easy to extend later: just add more entries.
COUPONS: dict[str, float] = {
    "SAPU50": 50.0,
}


class OrderService:
    def __init__(self, orders=order_repository, items=item_repository) -> None:
        self.orders = orders
        self.items = items

    def buy_now(self, item_id: int, payload: OrderCreate) -> dict:
        # 1. Does the item exist?
        item = self.items.get(item_id)
        if item is None:
            raise LookupError(f"Item {item_id} not found")

        # 2. Is it in stock? Now driven by quantity, not just a flag.
        if not item["in_stock"] or item["quantity"] <= 0:
            raise ValueError(f"'{item['name']}' is out of stock")

        # 3. Apply coupon (if any).
        original_price = item["price"]
        discount_percent = 0.0
        normalized_code: str | None = None

        if payload.coupon_code:
            normalized_code = payload.coupon_code.strip().upper()
            if normalized_code not in COUPONS:
                raise ValueError(f"Invalid coupon code: {payload.coupon_code}")
            discount_percent = COUPONS[normalized_code]

        final_price = round(original_price * (1 - discount_percent / 100), 2)

        # 4. Store the order separately.
        order = self.orders.create(
            {
                "item_id": item_id,
                "item_name": item["name"],
                "original_price": original_price,
                "discount_percent": discount_percent,
                "final_price": final_price,
                "coupon_code": normalized_code,
                "payment_method": payload.payment_method.value,
                "status": "confirmed",
            }
        )

        # 5. Decrement the item's stock by one. When it hits zero, also flip
        #    the in_stock flag so the two stay consistent. This is why the
        #    operation lives in the service: it coordinates BOTH stores.
        new_quantity = item["quantity"] - 1
        self.items.update(
            item_id,
            {"quantity": new_quantity, "in_stock": new_quantity > 0},
        )

        return order

    def list_orders(self) -> list[dict]:
        return self.orders.list()


order_service = OrderService()
