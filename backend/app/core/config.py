from functools import lru_cache
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", case_sensitive=False)

    env: str = "development"
    api_v1_prefix: str = "/api/v1"

    jwt_secret: str = Field(min_length=32)
    jwt_refresh_secret: str = Field(min_length=32)
    jwt_algorithm: str = "HS256"
    access_token_minutes: int = Field(default=15, ge=5, le=120)
    refresh_token_days: int = Field(default=14, ge=1, le=90)

    postgres_dsn: str
    redis_url: str
    neo4j_uri: str
    neo4j_user: str
    neo4j_password: str

    cors_allowed_origins: str = "http://localhost:3000"
    rate_limit_per_minute: int = Field(default=120, ge=10, le=5000)

    bootstrap_admin_email: str = "admin@example.com"
    bootstrap_admin_password: str = Field(default="ChangeThisPassword!123", min_length=12)
    bootstrap_org_id: str = "org-1"

    @field_validator("env")
    @classmethod
    def validate_env(cls, value: str) -> str:
        allowed = {"development", "staging", "production", "test"}
        if value not in allowed:
            raise ValueError(f"env must be one of {allowed}")
        return value

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.cors_allowed_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
