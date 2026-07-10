from fastapi import FastAPI

app = FastAPI(
    title="Enterprise Knowledge Platform - Ingestion Service",
    description="Handles document ingestion for the Enterprise Knowledge Platform.",
    version="1.0.0",
)