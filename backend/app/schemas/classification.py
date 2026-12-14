# Define and validate classification API requests and responses.

from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


class ClassificationRequest(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    subject: str = Field(
        min_length=1,
        max_length=200
    )

    description: str = Field(
        min_length=1,
        max_length=5000
    )


class ClassificationResponse(BaseModel):

    category: str | None

    local_category: str

    local_confidence: float = Field(
        ge=0.0,
        le=1.0
    )

    llm_category: str | None

    route: Literal["local", "llm", "human_review"]

    requires_human_review: bool

    total_tokens: int = Field(ge=0)

    latency_ms: float = Field(ge=0)

    error: str | None = None