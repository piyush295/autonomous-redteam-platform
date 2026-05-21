from fastapi import APIRouter
from app.api.v1.endpoints import auth, asm, graph

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(asm.router, prefix="/asm", tags=["asm"])
api_router.include_router(graph.router, prefix="/graph", tags=["graph"])
