from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import get_settings
from app.core.security import hash_password
from app.db.models.user import Organization, User


async def bootstrap_defaults(session: AsyncSession) -> None:
    settings = get_settings()

    org = await session.get(Organization, settings.bootstrap_org_id)
    if not org:
        session.add(Organization(id=settings.bootstrap_org_id, name="Default Organization"))

    existing = await session.execute(select(User).where(User.email == settings.bootstrap_admin_email))
    if not existing.scalar_one_or_none():
        session.add(
            User(
                id="u-1",
                org_id=settings.bootstrap_org_id,
                email=settings.bootstrap_admin_email,
                hashed_password=hash_password(settings.bootstrap_admin_password),
                role="admin",
                is_active=True,
            )
        )
    await session.commit()
