import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.api.v1.router import api_router
from app.core.config import get_settings
from app.core.logging import configure_logging
from app.db.bootstrap import bootstrap_defaults
from app.db.models import Base
from app.db.session import SessionLocal, engine
from app.middleware.security import attach_security_middleware

configure_logging()
settings = get_settings()
logger = logging.getLogger(__name__)

app = FastAPI(title="Autonomous Red Team Platform API", version="1.2.0")
attach_security_middleware(app)
app.include_router(api_router, prefix=settings.api_v1_prefix)


@app.on_event("startup")
async def startup() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    async with SessionLocal() as session:
        await bootstrap_defaults(session)


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    logger.exception("unhandled_error", extra={"path": request.url.path})
    return JSONResponse(status_code=500, content={"detail": "internal server error"})


@app.get("/healthz", tags=["health"])
async def healthcheck() -> dict[str, str]:
    return {"status": "ok", "env": settings.env}


@app.get("/metrics", tags=["health"])
async def metrics() -> dict[str, int]:
    return {"api_up": 1}
