from fastapi import APIRouter, Depends

from app.api.deps import require_roles
from app.schemas.auth import UserContext
from app.services.graph.service import GraphService

router = APIRouter()
service = GraphService()


@router.get("/blast-radius/{asset_id}")
async def blast_radius(asset_id: str, user: UserContext = Depends(require_roles("admin", "analyst", "red-team-operator", "viewer"))):
    return {"org_id": user.org_id, "nodes": await service.blast_radius(asset_id)}


@router.get("/shortest-path/{source_asset_id}/{target_asset_id}")
async def shortest_path(source_asset_id: str, target_asset_id: str, user: UserContext = Depends(require_roles("admin", "analyst", "red-team-operator"))):
    return {"org_id": user.org_id, "path": await service.shortest_path(source_asset_id, target_asset_id)}
