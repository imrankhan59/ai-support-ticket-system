# Centralize and validate backend application configuration.

from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL
from typing import Literal
from urllib.parse import quote

PROJECT_ROOT = Path(__file__).resolve().parents[3]
BACKEND_ROOT = PROJECT_ROOT / "backend"


class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=BACKEND_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    app_name: str = "AI Support Ticket System"
    app_version: str = "0.1.0"
    # PostgreSQL configuration
    postgres_user: str
    postgres_password: SecretStr
    postgres_db: str
    postgres_host: str = "127.0.0.1"
    postgres_port: int = Field(default=5433, ge=1, le=65535)

    # Database connection pool configuration
    db_pool_size: int = Field(default=5, ge=1)
    db_max_overflow: int = Field(default=10, ge=0)
    db_pool_timeout: int = Field(default=30, ge=1)
    db_connect_timeout: int = Field(default=5, ge=2)
    db_statement_timeout_ms: int = Field(default=10000, ge=1)

    # Redis configuration
    redis_host: str = "127.0.0.1"
    redis_port: int = Field(default=6379, ge=1, le=65535)
    redis_db: int = Field(default=0, ge=0)
    redis_password: SecretStr

    # Rate limiting configuration
    login_rate_limit: str = "5/minute"

    # JWT authentication settings
    jwt_secret_key: SecretStr
    jwt_algorithm: Literal["HS256"] = "HS256"
    jwt_access_token_expire_minutes: int = Field(
        default=30,
        ge=1
    )
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"

    dataset_version: str = "v3"

    confidence_threshold: float = Field(
        default=0.65,
        ge=0.0,
        le=1.0
    )

    groq_api_key: SecretStr
    groq_base_url: str = "https://api.groq.com/openai/v1"

    @property
    def model_dir(self) -> Path:
        return (
            PROJECT_ROOT
            / "artifacts"
            / "models"
            / "embedding_ml"
            / self.dataset_version
        )

    @property
    def embedding_model_path(self) -> Path:
        return self.model_dir / "encoder"

    @property
    def classifier_path(self) -> Path:
        return self.model_dir / "logistic_regression.joblib"

    @property
    def llm_config_path(self) -> Path:
        return (
            PROJECT_ROOT
            / "artifacts"
            / "evaluations"
            / "llm"
            / self.dataset_version
            / "metadata.json"
        )

    @property
    def database_url(self) -> URL:
        return URL.create(
            drivername="postgresql+psycopg",
            username=self.postgres_user,
            password=self.postgres_password.get_secret_value(),
            host=self.postgres_host,
            port=self.postgres_port,
            database=self.postgres_db
        )

    @property
    def redis_url(self) -> str:
        password = quote(
            self.redis_password.get_secret_value(),
            safe=""
        )

        return (
            f"redis://:{password}@"
            f"{self.redis_host}:{self.redis_port}/"
            f"{self.redis_db}"
        )


settings = Settings()