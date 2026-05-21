from fastapi import Depends, Header, HTTPException

from app.core.security import decode_token
from app.schemas.auth import UserContext


def get_current_user(authorization: str | None = Header(default=None)) -> UserContext:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="missing bearer token")
    token = authorization.replace("Bearer ", "", 1)
    try:
        payload = decode_token(token, token_type="access")
    except ValueError as exc:
        raise HTTPException(status_code=401, detail=str(exc)) from exc
    sub = payload.get("sub", "")
    parts = sub.split(":")
    if len(parts) != 3:
        raise HTTPException(status_code=401, detail="invalid subject")
    return UserContext(user_id=parts[0], org_id=parts[1], role=parts[2])


def require_roles(*roles: str):
    def checker(user: UserContext = Depends(get_current_user)) -> UserContext:
        if user.role not in roles:
            raise HTTPException(status_code=403, detail="insufficient permissions")
        return user

    return checker
