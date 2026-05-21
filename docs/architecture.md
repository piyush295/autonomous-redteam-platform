# Architecture Overview

The platform uses modular services and defensive validation workflows:
- **FastAPI Control Plane**: API-first service with JWT auth, RBAC dependencies, and security middleware.
- **ASM Service Layer**: safe, read-only scan orchestration and normalized inventory responses.
- **Attack Graph Analytics**: Neo4j query abstraction with blast-radius and shortest-path APIs.
- **Frontend SOC Console**: Next.js dashboard shell with role-aware navigation-ready layout.
- **Workers + Redis**: queue-oriented asynchronous execution model for scheduled operations.

Security controls include strict headers, configurable CORS, token validation, and request throttling.
