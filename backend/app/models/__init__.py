# Register application database models and association tables.

from backend.app.models.role import Role
from backend.app.models.permission import Permission
from backend.app.models.user import User
from backend.app.models.associations import (
    user_roles,
    role_permissions
)


__all__ = [
    "Role",
    "Permission",
    "User",
    "user_roles",
    "role_permissions"
]