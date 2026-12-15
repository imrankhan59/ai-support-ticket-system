import logging

from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from backend.app.db.session import get_db

from backend.app.core.rate_limiter import limiter
from backend.app.core.settings import settings

from backend.app.schemas.auth import (
    RegisterRequest,
    UserResponse,
    LoginRequest,
    TokenResponse
)
from backend.app.services.auth_service import (
    register_customer,
    login_user,
    EmailAlreadyExistsError,
    CustomerRoleNotFoundError,
    InvalidCredentialsError
)


logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# Customer registration endpoint.
@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register(
    payload: RegisterRequest,
    db: Session = Depends(get_db)
):
    try:
        return register_customer(db, payload)

    except EmailAlreadyExistsError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    except CustomerRoleNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration is currently unavailable"
        )


@router.post(
    "/login",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK
)
@limiter.limit(settings.login_rate_limit)
def login(
    request: Request,
    payload: LoginRequest,
    db: Session = Depends(get_db)
):
    try:
        token = login_user(db, payload)

        logger.info("User authentication successful")

        return TokenResponse(access_token=token)

    except InvalidCredentialsError:
        logger.warning(
            "User authentication failed: invalid credentials"
        )

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )