# Threat Model

Primary risks addressed:
- Tenant data leakage across organizations
- Token compromise and session abuse
- Unsafe scanning behavior impacting third-party systems
- Misconfigured graph permissions exposing attack paths

Controls:
- JWT rotation, refresh controls, role checks
- Audit logging and request tracing
- Read-only validation constraints and explicit safe wrappers
- Security headers, CORS restrictions, strict schema validation
