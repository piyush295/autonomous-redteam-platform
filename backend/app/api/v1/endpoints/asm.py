from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from app.api.deps import require_roles
from app.schemas.auth import UserContext
from app.services.asm.service import scan_domain

router = APIRouter()


class AsmScanRequest(BaseModel):
    domain: str = Field(pattern=r"^(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}$")


@router.post("/scan")
async def create_scan(payload: AsmScanRequest, user: UserContext = Depends(require_roles("admin", "analyst", "red-team-operator"))):
    return await scan_domain(payload.domain, user.org_id)
