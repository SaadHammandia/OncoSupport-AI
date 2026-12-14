
from fastapi import FastAPI

from app.core.config import settings


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=(
        "Academic multilingual medical information "
        "and orientation prototype."
    ),
)


@app.get("/health", tags=["System"])
def health_check():
    return {
        "status": "ok",
        "application": settings.app_name,
        "version": settings.app_version,
        "environment": settings.app_env,
    }


@app.get("/", tags=["System"])
def root():
    return {
        "message": "Welcome to OncoSupport AI",
        "documentation": "/docs",
    }
