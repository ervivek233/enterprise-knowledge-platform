from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.documents import router as documents_router


app = FastAPI(
    title="Enterprise Knowledge Platform - Ingestion Service",
    description="Handles document ingestion for the Enterprise Knowledge Platform.",
    version="1.0.0",
)

app.include_router(health_router)
app.include_router(documents_router)