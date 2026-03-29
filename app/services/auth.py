from datetime import timedelta

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.core.config import settings
from app.core.security import create_access_token, scopes_for_roles
from app.models.roles import Role, UserRoleLink
from app.models.tokens import Token
from app.models.users import User


async def get_user_role_names(session: AsyncSession, user_id) -> list[str]:
    stmt_roles = (
        select(Role.name)
        .join(UserRoleLink, Role.id == UserRoleLink.role_id)
        .where(UserRoleLink.user_id == user_id)
    )
    return (await session.exec(stmt_roles)).all()


async def build_access_token_for_user(session: AsyncSession, user: User) -> Token:
    role_names = await get_user_role_names(session=session, user_id=user.id)
    scopes_list = scopes_for_roles(role_names)
    scope_str = " ".join(scopes_list)
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return Token(
        access_token=create_access_token(
            subject=user.id,
            expires_delta=access_token_expires,
            scope=scope_str,
        )
    )
