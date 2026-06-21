from typing import Literal

from pydantic import AnyHttpUrl, AnyUrl, Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Settings read from environment variables."""

    backend_log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = Field(
        "DEBUG",
        title="Log level",
        description="The log level of the backend application.",
        examples=["DEBUG"],
    )

    database_uri: AnyUrl = Field(
        AnyUrl("sqlite+aiosqlite:///:memory:"),
        title="Database URI",
        description="The URI for the database.",
        examples=["postgresql+asyncpg://user:password@my-host:5432/my-db"],
    )

    frontend_url: AnyHttpUrl | None = Field(
        None,
        title="Frontend URL",
        description="The URL of the frontend application.",
        examples=["https://my.frontend.com"],
    )

    oidc_audience: str | None = Field(
        None,
        title="OIDC Audience",
        description="The audience claim required in JWT tokens.",
        examples=["backend"],
    )

    oidc_issuer: AnyHttpUrl | None = Field(
        None,
        title="OIDC Issuer",
        description="The issuer of the OIDC application.",
        examples=["https://my.keycloak.com/realms/my-realm"],
    )

    oidc_url: AnyHttpUrl | None = Field(
        None,
        title="OIDC URL",
        description="The URL of the OIDC application.",
        examples=["https://my.keycloak.com/realms/my-realm"],
    )
