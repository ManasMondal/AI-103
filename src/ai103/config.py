"""Environment-driven settings. Values come from the process env or a local .env file."""

from __future__ import annotations

import os
import re
from dataclasses import dataclass

from dotenv import load_dotenv

_ENDPOINT_RE = re.compile(r"^https://[A-Za-z0-9-]+\.services\.ai\.azure\.com/api/projects/[A-Za-z0-9._-]+/?$")


class ConfigError(ValueError):
    """Raised when required configuration is missing or malformed."""


@dataclass(frozen=True)
class Settings:
    project_endpoint: str
    model_deployment: str
    appinsights_connection_string: str | None = None


def load_settings(*, load_env_file: bool = True) -> Settings:
    if load_env_file:
        load_dotenv()

    endpoint = os.environ.get("FOUNDRY_PROJECT_ENDPOINT", "").strip()
    if not endpoint:
        raise ConfigError("FOUNDRY_PROJECT_ENDPOINT is not set. Copy .env.example to .env.")
    if not _ENDPOINT_RE.match(endpoint):
        raise ConfigError(
            "FOUNDRY_PROJECT_ENDPOINT must look like "
            "https://<resource>.services.ai.azure.com/api/projects/<project>"
        )

    model = os.environ.get("FOUNDRY_MODEL_DEPLOYMENT", "").strip()
    if not model:
        raise ConfigError("FOUNDRY_MODEL_DEPLOYMENT is not set.")

    conn = os.environ.get("APPLICATIONINSIGHTS_CONNECTION_STRING", "").strip() or None
    return Settings(endpoint.rstrip("/"), model, conn)
