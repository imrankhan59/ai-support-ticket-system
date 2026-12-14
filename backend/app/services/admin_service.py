import logging

from sqlalchemy import select, func
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from backend.app.models import User, Role
from backend.app.schemas.auth import CreateEmployeeRequest
from backend.app.core.security import hash_password
from backend.app.services.auth_service import EmailAlreadyExistsError

logger = logging.getLogger(__name__)


class EmployeeRoleNotFoundError(Exception):
    pass


def create_employee(
    db: Session,
    payload: CreateEmployeeRequest
) -> User:

    email = payload.email.lower()

    existing_user = db.scalar(
        select(User).where(func.lower(User.email) == email)
    )

    if existing_user is not None:
        raise EmailAlreadyExistsError("Email already registered")

    employee_role = db.scalar(
        select(Role).where(Role.name == "employee")
    )

    if employee_role is None:
        logger.error("Employee role is not configured")
        raise EmployeeRoleNotFoundError(
            "Employee role is not configured"
        )

    user = User(
        full_name=payload.full_name,
        email=email,
        password_hash=hash_password(payload.password)
    )

    user.roles.append(employee_role)

    db.add(user)

    try:
        db.commit()

    except IntegrityError as exc:
        db.rollback()

        constraint_name = getattr(
            getattr(exc.orig, "diag", None),
            "constraint_name",
            None
        )

        if constraint_name == "uq_users_email_lower":
            raise EmailAlreadyExistsError(
                "Email already registered"
            ) from exc

        raise

    logger.info(
        "Employee account created: user_id=%s",
        user.id
    )

    return user