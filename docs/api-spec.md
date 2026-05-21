# API Spec (Phase 2)

Base path: `/api/v1`

## Auth
- `POST /auth/login` -> access + refresh JWT with role/org scoped subject

## ASM
- `POST /asm/scan` -> RBAC protected (`admin|analyst|red-team-operator`), safe-read-only scan queue response

## Graph
- `GET /graph/blast-radius/{asset_id}` -> RBAC protected blast-radius node set + relationship score
- `GET /graph/shortest-path/{source_asset_id}/{target_asset_id}` -> shortest attack path and risk level

## Platform
- `GET /healthz`
- `GET /metrics`
