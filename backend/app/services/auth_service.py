from sqlalchemy import select, func
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from backend.app.models import User, Role
from backend.app.schemas.auth import RegisterRequest, LoginRequest
from backend.app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)


class EmailAlreadyExistsError(Exception):
    pass


class CustomerRoleNotFoundError(Exception):
    pass


class InvalidCredentialsError(Exception):
    pass


# Reduce timing differences for nonexistent accounts.
DUMMY_PASSWORD_HASH = hash_password("dummy-password-not-used-for-login")


# Customer registration service.
def register_customer(
    db: Session,
    payload: RegisterRequest
) -> User:

    email = payload.email.lower()

    existing_user = db.scalar(
        select(User).where(
            func.lower(User.email) == email
        )
    )

    if existing_user is not None:
        raise EmailAlreadyExistsError(
            "Email already registered"
        )

    customer_role = db.scalar(
        select(Role).where(Role.name == "customer")
    )

    if customer_role is None:
        raise CustomerRoleNotFoundError(
            "Customer role is not configured"
        )

    user = User(
        full_name=payload.full_name,
        email=email,
        password_hash=hash_password(payload.password)
    )

    user.roles.append(customer_role)

    db.add(user)

    try:
        db.commit()

    except IntegrityError as exc:
        db.rollback()

        if (
            getattr(
                getattr(exc.orig, "diag", None),
                "constraint_name",
                None
            ) == "uq_users_email_lower"
        ):
            raise EmailAlreadyExistsError(
                "Email already registered"
            ) from exc

        raise

    return user


# User login service.
def login_user(
    db: Session,
    payload: LoginRequest
) -> str:

    email = payload.email.lower()

    user = db.scalar(
        select(User).where(
            func.lower(User.email) == email
        )
    )

    password_hash = (
        user.password_hash
        if user is not None
        else DUMMY_PASSWORD_HASH
    )

    password_valid = verify_password(
        payload.password,
        password_hash
    )

    if user is None or not password_valid or not user.is_active:
        raise InvalidCredentialsError(
            "Invalid email or password"
        )

    return create_access_token(user.id)