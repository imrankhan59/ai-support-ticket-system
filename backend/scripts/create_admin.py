# Securely create the initial administrator account.

import logging
from getpass import getpass

from pydantic import ValidationError
from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError

from backend.app.core.logging_config import configure_logging
from backend.app.core.security import hash_password
from backend.app.db.session import SessionLocal
from backend.app.models import User, Role
from backend.app.schemas.auth import RegisterRequest


configure_logging()

logger = logging.getLogger(__name__)


def create_admin() -> None:

    # Collect administrator information.
    full_name = input("Full name: ")
    email = input("Email: ")
    password = getpass("Password: ")
    confirm_password = getpass("Confirm password: ")

    if password != confirm_password:
        print("Passwords do not match.")
        return

    # Validate administrator information.
    try:
        payload = RegisterRequest(
            full_name=full_name,
            email=email,
            password=password
        )

    except ValidationError as exc:
        for error in exc.errors():
            field = ".".join(str(item) for item in error["loc"])

            logger.warning(
                "Validation failed: field=%s, error=%s",
                field,
                error["type"]
            )

            print(f"{field}: {error['msg']}")

        return

    normalized_email = payload.email.lower()

    try:
        with SessionLocal.begin() as db:

            # Retrieve the admin role.
            admin_role = db.scalar(
                select(Role).where(Role.name == "admin")
            )

            if admin_role is None:
                logger.error("Admin role is not configured")
                return

            # Check whether an administrator already exists.
            existing_admin = db.scalar(
                select(User.id)
                .where(User.roles.any(Role.name == "admin"))
                .limit(1)
            )

            if existing_admin is not None:
                logger.warning("Administrator already exists")
                return

            # Check whether the email is already registered.
            existing_user = db.scalar(
                select(User).where(
                    func.lower(User.email) == normalized_email
                )
            )

            if existing_user is not None:
                logger.warning("Account creation denied: email already registered")
                return

            # Create the administrator.
            user = User(
                full_name=payload.full_name,
                email=normalized_email,
                password_hash=hash_password(payload.password)
            )

            # Assign the admin role.
            user.roles.append(admin_role)

            db.add(user)
            db.flush()

            user_id = user.id

        logger.info(
            "Administrator created successfully: user_id=%s",
            user_id
        )

    except IntegrityError:
        logger.error("Administrator creation failed: database constraint violation")


if __name__ == "__main__":
    create_admin()