"""Application entry point — wires everything together.

This file stays tiny no matter how big your app grows. It creates the app
and includes routers. To add a new feature (say, "users"), you build a
users router in app/api/routes/users.py and add ONE include_router line here.
"""

from fastapi import FastAPI

from app.api.routes import items
from app.core.config import setting

app = FastAPI(title=settings.APP_NAME, version=settings.VERSION)

# Plug in each feature's router.
app.include_router(items.router)


@app.get("/")
def health_check():
    return {"status": "ok", "app": settings.APP_NAME}
