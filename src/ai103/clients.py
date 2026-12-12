"""Client factories for a Foundry project (Azure AI Projects 2.x)."""

from __future__ import annotations

from azure.ai.projects import AIProjectClient
from openai import OpenAI

from ai103.auth import get_credential
from ai103.config import Settings, load_settings


def get_project_client(settings: Settings | None = None) -> AIProjectClient:
    settings = settings or load_settings()
    return AIProjectClient(endpoint=settings.project_endpoint, credential=get_credential())


def get_openai_client(project: AIProjectClient, agent_name: str | None = None) -> OpenAI:
    """OpenAI-compatible client for the project.

    With ``agent_name`` the client is bound to that agent, so ``responses.create`` talks to
    the agent. Without it, calls go straight to a model deployment.
    """
    if agent_name:
        return project.get_openai_client(agent_name=agent_name)
    return project.get_openai_client()
