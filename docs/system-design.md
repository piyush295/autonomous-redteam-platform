# System Design

## Core services
1. API Gateway service (FastAPI): authn/authz, tenant-aware APIs, orchestration triggers.
2. ASM pipeline: controlled recon wrappers, normalization, asset inventory updates.
3. Graph analytics service (Neo4j): blast radius, shortest-path, privilege relationships.
4. AI orchestration service: provider abstraction, prompt templates, agent workflows.
5. Worker runtime: async job scheduling and retry-safe processing.

## Data stores
- PostgreSQL: tenants, users, assets, findings, audits.
- Neo4j: attack graph relationships and path analytics.
- Redis: queueing, temporary state, caching/rate-limit evolution.

## Observability
- Structured JSON logging at app boundary.
- `/healthz` and `/metrics` endpoints for scraping.
