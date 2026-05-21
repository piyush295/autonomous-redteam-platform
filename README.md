# Autonomous Red Team Platform

Enterprise SaaS platform for continuous adversarial validation with safe, defensive-only simulations.

## Monorepo Layout
- `backend/`: FastAPI async microservice foundation (auth, ASM, graph APIs)
- `frontend/`: Next.js dashboard shell
- `graph-engine/`, `orchestration/`, `agents/`: upcoming phase services
- `infrastructure/`, `docker/`, `monitoring/`: deployment and ops artifacts
- `docs/`: architecture and security documentation

## Quick Start
1. `cp .env.example .env`
2. `docker compose up --build`
3. API: `http://localhost:8000/docs`
4. UI: `http://localhost:3000`
