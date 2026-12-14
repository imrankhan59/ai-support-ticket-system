import logging

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.core.dependencies import require_permission
from backend.app.db.session import get_db
from backend.app.models import User
from backend.app.schemas.auth import CreateEmployeeRequest, UserResponse
from backend.app.services.admin_service import (
    create_employee,
    EmployeeRoleNotFoundError
)
from backend.app.services.auth_service import EmailAlreadyExistsError

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/admin",
    tags=["Administration"]
)


@router.post(
    "/employees",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register_employee(
    payload: CreateEmployeeRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission("users:manage")
    )
):
    try:
        employee = create_employee(db, payload)

        logger.info(
            "Employee created: admin_id=%s, employee_id=%s",
            current_user.id,
            employee.id
        )

        return employee

    except EmailAlreadyExistsError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    except EmployeeRoleNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Employee creation is currently unavailable"
        )