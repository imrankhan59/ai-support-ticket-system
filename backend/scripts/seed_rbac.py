from sqlalchemy import select

from backend.app.db.session import SessionLocal
from backend.app.models import Role, Permission


ROLES = {
    "customer": "Customer submitting support tickets",
    "employee": "Employee handling support tickets",
    "admin": "Administrator managing the support system",
}


PERMISSIONS = {
    "tickets:create": "Create support tickets",
    "tickets:read_own": "Read own support tickets",
    "tickets:read_assigned": "Read assigned support tickets",
    "tickets:read_all": "Read all support tickets",
    "tickets:classify": "Access internal ticket classification",
    "tickets:review": "Review and correct AI-generated results",
    "metrics:read": "View system and AI performance metrics",
    "users:manage": "Manage employee accounts",
}


ROLE_PERMISSIONS = {
    "customer": [
        "tickets:create",
        "tickets:read_own",
    ],
    "employee": [
        "tickets:create",
        "tickets:read_own",
        "tickets:read_assigned",
        "tickets:classify",
        "tickets:review",
        "metrics:read",
    ],
    "admin": list(PERMISSIONS.keys()),
}


def seed_rbac():
    with SessionLocal.begin() as db:

        roles = {}
        permissions = {}

        # Create roles if they do not already exist.
        for name, description in ROLES.items():
            role = db.scalar(
                select(Role).where(Role.name == name)
            )

            if role is None:
                role = Role(
                    name=name,
                    description=description
                )
                db.add(role)

            roles[name] = role

        # Create permissions if they do not already exist.
        for name, description in PERMISSIONS.items():
            permission = db.scalar(
                select(Permission).where(
                    Permission.name == name
                )
            )

            if permission is None:
                permission = Permission(
                    name=name,
                    description=description
                )
                db.add(permission)

            permissions[name] = permission

        db.flush()

        # Assign permissions to each role.
        for role_name, permission_names in ROLE_PERMISSIONS.items():
            role = roles[role_name]

            for permission_name in permission_names:
                permission = permissions[permission_name]

                if permission not in role.permissions:
                    role.permissions.append(permission)

    print("Roles and permissions seeded successfully.")


if __name__ == "__main__":
    seed_rbac()