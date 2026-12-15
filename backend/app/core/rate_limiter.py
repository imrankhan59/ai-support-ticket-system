import logging

from slowapi import Limiter
from slowapi.util import get_remote_address

from backend.app.core.settings import settings

logger = logging.getLogger(__name__)

limiter = Limiter(
    key_func=get_remote_address,
    storage_uri=settings.redis_url,
    strategy="fixed-window",
    key_prefix="support-ticket",
    storage_options={
        "socket_connect_timeout": 5,
        "socket_timeout": 5
    },
    swallow_errors=False,
    in_memory_fallback_enabled=False
)

logger.info("Redis-backed rate limiter configured")