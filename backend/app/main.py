from fastapi import FastAPI

from backend.app.api import detections, health
from backend.app.core.config import settings
from backend.app.db import models  # noqa: F401
from backend.app.db.database import Base, engine


def create_app() -> FastAPI:
    Base.metadata.create_all(bind=engine)

    app = FastAPI(title=settings.app_name)
    app.include_router(health.router)
    app.include_router(detections.router)
    return app


app = create_app()
