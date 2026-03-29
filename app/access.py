from uuid import UUID

from fastapi import HTTPException

from app.models.users import User


def ensure_user_access(current_user: User, target_user_id: UUID) -> None:
    if current_user.id != target_user_id:
        raise HTTPException(status_code=403, detail="Access denied")


def ensure_active_user(current_user: User) -> None:
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
