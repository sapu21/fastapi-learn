"""Order storage — kept SEPARATE from items, as requested.

Orders are their own collection with their own ids. This mirrors how a real
database would have a separate `orders` table from the `items` table.
"""


class OrderRepository:
    def __init__(self) -> None:
        self._orders: dict[int, dict] = {}
        self._next_id: int = 1

    def create(self, data: dict) -> dict:
        order = {"id": self._next_id, **data}
        self._orders[self._next_id] = order
        self._next_id += 1
        return order

    def list(self) -> list[dict]:
        return list(self._orders.values())

    def get(self, order_id: int) -> dict | None:
        return self._orders.get(order_id)


# A single shared instance, separate from item_repository.
order_repository = OrderRepository()
