FROM python:3.12-slim
WORKDIR /app
COPY backend/pyproject.toml /app/pyproject.toml
RUN pip install --no-cache-dir fastapi uvicorn[standard] 'sqlalchemy[asyncio]' asyncpg pydantic-settings 'passlib[bcrypt]' 'python-jose[cryptography]' redis neo4j httpx email-validator
COPY backend/app /app/app
CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8000"]
