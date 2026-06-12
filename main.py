from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI(title="My First FastAPI App")


# A Pydantic model defines the shape of request/response data.
# FastAPI uses it to validate input and auto-generate docs.
class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True


# A fake in-memory "database"
items: dict[int, Item] = {}


# GET / — the root endpoint
@app.get("/")
def read_root():
    return {"message": "Hello FastAPI"}


# GET /items — list everything
@app.get("/items")
def list_items():
    return items


# --- QUERY PARAMETERS ---------------------------------------------

# 1) REQUIRED query param: `q` has no default, so the caller MUST provide it.
#    URL: /search?q=coffee
@app.get("/search")
def search(q: str):
    return {"you_searched_for": q}


# 2) OPTIONAL query params with defaults: skip & limit.
#    URL: /catalog            -> uses defaults (skip=0, limit=10)
#    URL: /catalog?skip=5&limit=2
@app.get("/catalog")
def catalog(skip: int = 0, limit: int = 10):
    all_items = list(items.values())
    return all_items[skip : skip + limit]


# 3) OPTIONAL param that can be omitted entirely (None default).
#    Plus validation with Query(): min/max length, etc.
#    URL: /filter
#    URL: /filter?name=cof&max_price=5
@app.get("/filter")
def filter_items(
    name: str | None = Query(default=None, min_length=2, max_length=50),
    max_price: float | None = None,
):
    results = list(items.values())
    if name is not None:
        results = [i for i in results if name.lower() in i.name.lower()]
    if max_price is not None:
        results = [i for i in results if i.price <= max_price]
    return results


# GET /items/{item_id} — a path parameter
@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id]


# POST /items/{item_id} — a request body (the Item model)
@app.post("/items/{item_id}")
def create_item(item_id: int, item: Item):
    items[item_id] = item
    return {"created": item_id, "item": item}
