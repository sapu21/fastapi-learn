"""Repository layer — the ONLY place that talks to storage.

Right now it's a fake in-memory dict. The whole point of isolating it here:
the day you switch to PostgreSQL/SQLAlchemy, you rewrite ONLY this file.
Nothing in your services or routes changes, because they just call these
methods and don't know (or care) how data is actually stored.
"""


class ItemRepository:
    def __init__(self) -> None:
        self._items: dict[int, dict] = {}
        self._next_id: int = 1

    def list(self, skip: int = 0, limit: int = 10) -> list[dict]:
        return list(self._items.values())[skip : skip + limit]

    def get(self, item_id: int) -> dict | None:
        return self._items.get(item_id)

    def create(self, data: dict) -> dict:
        item = {"id": self._next_id, **data}
        self._items[self._next_id] = item
        self._next_id += 1
        return item

    def update(self, item_id: int, data: dict) -> dict | None:
        existing = self._items.get(item_id)
        if existing is None:
            return None
        existing.update(data)
        return existing

    def delete(self, item_id: int) -> bool:
        return self._items.pop(item_id, None) is not None


# A single shared instance the rest of the app imports.
item_repository = ItemRepository()
