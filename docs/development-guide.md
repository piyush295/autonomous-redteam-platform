# Development Guide

## Backend standards
- Async-first FastAPI handlers and service methods.
- Use dependency injection (`app/api/deps.py`) for auth and RBAC checks.
- Use typed schemas for all request/response contracts.
- Avoid unsafe execution patterns; defensive-only validation logic.

## Data layer
- SQLAlchemy async engine/session is configured in `app/db/session.py`.
- Core models: `Organization`, `User` with indexed tenant/email access.
- Default bootstrap creates base org/admin from environment on startup.

## Security baseline
- JWT access/refresh split secrets and claim validation.
- Request rate limiting middleware enabled by default.
- Secure headers + restricted CORS from environment config.

## Local workflow
- `docker compose up --build`
- login with `BOOTSTRAP_ADMIN_EMAIL` / `BOOTSTRAP_ADMIN_PASSWORD`
- `python -m compileall backend/app`
