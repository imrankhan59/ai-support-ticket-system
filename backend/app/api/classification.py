# Expose the hybrid classification service through a FastAPI endpoint.

from fastapi import APIRouter, Request

from backend.app.schemas.classification import (
    ClassificationRequest,
    ClassificationResponse
)


router = APIRouter(
    prefix="/classification",
    tags=["Classification"]
)


@router.post(
    "/predict",
    response_model=ClassificationResponse
)
def classify_ticket(
    payload: ClassificationRequest,
    request: Request
):

    classifier = request.app.state.classifier

    result = classifier.classify(
        subject=payload.subject,
        description=payload.description
    )

    return result