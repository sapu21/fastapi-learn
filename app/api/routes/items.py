"""Route layer — THIN. Its only job is to translate HTTP <-> Python.

Notice how short each function is. It:
  1. receives validated input (FastAPI does that via the schema)
  2. calls the service
  3. turns the result into the right HTTP response / status code

No business logic here. No database calls here. That discipline is what
keeps a growing codebase sane.
"""

from fastapi import APIRouter, HTTPException, status

from app.schemas.item import ItemCreate, ItemRead, ItemUpdate
from app.services.item_service import item_service

# A router is a "mini-app". main.py plugs it in. The prefix means every
# path below automatically starts with /items, and they're grouped as
# "items" in the /docs UI.
router = APIRouter(prefix="/items", tags=["items"])


@router.get("", response_model=list[ItemRead])
def list_items(skip: int = 0, limit: int = 10):
    return item_service.list_items(skip, limit)


@router.get("/{item_id}", response_model=ItemRead)
def get_item(item_id: int):
    item = item_service.get_item(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.post("", response_model=ItemRead, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate):
    try:
        return item_service.create_item(payload)
    except ValueError as e:
        # Translate a business error into the right HTTP status code.
        raise HTTPException(status_code=409, detail=str(e))


@router.patch("/{item_id}", response_model=ItemRead)
def update_item(item_id: int, payload: ItemUpdate):
    item = item_service.update_item(item_id, payload)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int):
    if not item_service.delete_item(item_id):
        raise HTTPException(status_code=404, detail="Item not found")
