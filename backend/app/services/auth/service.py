from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import create_token, verify_password
from app.db.repositories.user_repository import UserRepository


class AuthService:
    def __init__(self, session: AsyncSession):
        self.user_repo = UserRepository(session)

    async def authenticate_user(self, email: str, password: str):
        user = await self.user_repo.get_by_email(email)
        if not user or not user.is_active:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

    @staticmethod
    def issue_tokens(user_id: str, role: str, org_id: str) -> dict[str, str]:
        subject = f"{user_id}:{org_id}:{role}"
        return {
            "access_token": create_token(subject, "access"),
            "refresh_token": create_token(subject, "refresh"),
        }
