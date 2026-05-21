# Deployment Guide

## Local
- Use `docker compose up --build` with `.env` from `.env.example`.

## Production Baseline
- Managed PostgreSQL, Redis, Neo4j
- Secret injection via vault/KMS
- Ingress TLS termination + WAF
- Horizontal scaling for API and worker deployments
- Metrics/log export to SIEM and observability stack
