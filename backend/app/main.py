# Initialize FastAPI, manage model lifecycle, and register API routes.

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from langfuse import get_client
from sqlalchemy import text

from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from backend.app.core.rate_limiter import limiter
from redis.exceptions import RedisError
from limits.errors import StorageError

from backend.app.core.settings import settings
from backend.app.core.logging_config import configure_logging
from backend.app.services.hybrid_classifier import HybridClassifier
from backend.app.api.classification import router as classification_router
from backend.app.api.auth import router as auth_router
from backend.app.api.admin import router as admin_router
from backend.app.db.session import engine


# Initialize centralized logging.
configure_logging()

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Starting application: %s", settings.app_name)

    try:
        # Verify database connectivity before accepting requests.
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        # Initialize the hybrid classification service.
        app.state.classifier = HybridClassifier()

        yield

    finally:
        # Flush pending traces and release database resources.
        try:
            get_client().flush()
        finally:
            engine.dispose()


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    lifespan=lifespan
)

app.state.limiter = limiter

app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)

@app.exception_handler(RedisError)
@app.exception_handler(StorageError)
async def rate_limit_storage_exception_handler(
    request: Request,
    exc: Exception
):
    logger.error(
        "Redis storage unavailable: path=%s, error_type=%s",
        request.url.path,
        type(exc).__name__
    )

    return JSONResponse(
        status_code=503,
        content={
            "detail": "Service temporarily unavailable. Please try again later."
        }
    )


# Prevent sensitive input from appearing in validation errors.
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    errors = [
        {
            "loc": error["loc"],
            "msg": error["msg"],
            "type": error["type"]
        }
        for error in exc.errors()
    ]

    return JSONResponse(
        status_code=422,
        content={"detail": errors}
    )


# Configure cross-origin requests from the frontend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"]
)


# Register application routers.
app.include_router(classification_router, prefix="/api")
app.include_router(auth_router, prefix="/api")
app.include_router(admin_router, prefix="/api")


@app.get("/health")
def health_check():
    return {"status": "healthy"}