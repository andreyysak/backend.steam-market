from fastapi import FastAPI

from app.core.config import settings
from app.db.session import get_db


app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
)


@app.get("/")
async def root():
    return {
        "app_name": settings.app_name,
        "debug": settings.debug,
        "message": "Backend is running!",
    }
