from typing import Literal

from pydantic import AnyHttpUrl, Field, PostgresDsn
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Settings read from environment variables."""

    backend_log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = Field(
        "DEBUG",
        title="Log level",
        description="The log level of the backend application.",
        examples=["DEBUG"],
    )

    database_uri: PostgresDsn = Field(
        ...,
        title="Database URI",
        description="The URI for the database.",
        examples=["postgresql+asyncpg://user:password@my-host:5432/my-db"],
    )

    frontend_url: AnyHttpUrl = Field(
        ...,
        title="Frontend URL",
        description="The URL of the frontend application.",
        examples=["https://my.frontend.com"],
    )

    oidc_audience: str = Field(
        ...,
        title="OIDC Audience",
        description="The audience claim required in JWT tokens.",
        examples=["backend"],
    )

    oidc_issuer: AnyHttpUrl = Field(
        ...,
        title="OIDC Issuer",
        description="The issuer of the OIDC application.",
        examples=["https://my.keycloak.com/realms/my-realm"],
    )

    oidc_url: AnyHttpUrl = Field(
        ...,
        title="OIDC URL",
        description="The URL of the OIDC application.",
        examples=["https://my.keycloak.com/realms/my-realm"],
    )
