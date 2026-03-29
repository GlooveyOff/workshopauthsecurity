from uuid import UUID

from sqlmodel.ext.asyncio.session import AsyncSession

from app.repositories.users import get_user_by_username


async def ensure_username_available(
    session: AsyncSession,
    username: str,
    current_user_id: UUID | None = None,
) -> None:
    existing_user = await get_user_by_username(session=session, username=username)
    if existing_user is None:
        return
    if current_user_id is not None and existing_user.id == current_user_id:
        return
    raise ValueError("Username already exists")
