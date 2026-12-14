# Define the user account model for authentication and authorization.

from datetime import datetime
from uuid import UUID, uuid4
from typing import TYPE_CHECKING
from sqlalchemy.orm import relationship
from backend.app.models.associations import user_roles

from sqlalchemy import (
    Boolean,
    DateTime,
    String,
    Uuid,
    func,
    true,
    false,
    Index
)
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.db.base import Base

if TYPE_CHECKING:
    from backend.app.models.role import Role


class User(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid4
    )

    email: Mapped[str] = mapped_column(
        String(254),
        nullable=False
    )

    full_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default=true(),
        nullable=False
    )


    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    __table_args__ = (
        Index(
            "uq_users_email_lower",
            func.lower(email),
            unique=True
        ),
    )

    roles: Mapped[list["Role"]] = relationship(
    secondary=user_roles,
    back_populates="users"
    )