"""Service layer — your BUSINESS LOGIC lives here.

This is the heart of your question. Routes should stay thin (just handle
HTTP); the database should stay dumb (just store/fetch). All the "rules of
your business" go in between, right here. Examples of business logic:
  - "an item over $1000 must be flagged for manual review"
  - "discount the price by 10% for in-stock clearance items"
  - "you can't create two items with the same name"

Keeping it here means: (1) it's testable WITHOUT spinning up a web server,
(2) you can reuse it from a CLI, a background job, etc., and (3) your route
functions stay short and readable.
"""

from app.db.repository import item_repository
from app.schemas.item import ItemCreate, ItemUpdate


class ItemService:
    def __init__(self, repository=item_repository) -> None:
        self.repo = repository

    def list_items(self, skip: int, limit: int) -> list[dict]:
        return self.repo.list(skip=skip, limit=limit)

    def get_item(self, item_id: int) -> dict | None:
        return self.repo.get(item_id)

    def create_item(self, payload: ItemCreate) -> dict:
        # --- BUSINESS RULE: no duplicate names allowed ---
        for existing in self.repo.list(skip=0, limit=10_000):
            if existing["name"].lower() == payload.name.lower():
                raise ValueError(f"An item named '{payload.name}' already exists")

        data = payload.model_dump()

        # --- BUSINESS RULE: expensive items need review before going live ---
        if data["price"] > 1000:
            data["in_stock"] = False

        return self.repo.create(data)

    def update_item(self, item_id: int, payload: ItemUpdate) -> dict | None:
        # exclude_unset=True -> only send fields the client actually provided
        changes = payload.model_dump(exclude_unset=True)
        return self.repo.update(item_id, changes)

    def delete_item(self, item_id: int) -> bool:
        return self.repo.delete(item_id)


item_service = ItemService()
