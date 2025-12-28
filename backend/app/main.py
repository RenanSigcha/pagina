from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine
from app import models  # noqa: F401

if settings.create_tables_on_startup:
    Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.project_name)
app.include_router(api_router, prefix=settings.api_v1_str)
