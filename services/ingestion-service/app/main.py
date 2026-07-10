from fastapi import FastAPI

from app.api.health import router as health_router


app = FastAPI(
    title="Enterprise Knowledge Platform - Ingestion Service",
    description="Handles document ingestion for the Enterprise Knowledge Platform.",
    version="1.0.0",
)

app.include_router(health_router)