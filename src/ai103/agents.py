"""Thin helpers over the Foundry agents API (Azure AI Projects 2.x).

Pattern (from the Learn quickstart "Get started with Microsoft Foundry SDK"):
  1. project.agents.create_version(...)  -> a named, versioned prompt agent
  2. openai = project.get_openai_client(agent_name=...)
  3. openai.conversations.create()       -> server-side conversation (history tracked for you)
  4. openai.responses.create(conversation=..., input=...)
"""

from __future__ import annotations

from collections.abc import Iterable

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition

from ai103.clients import get_openai_client


def create_prompt_agent(
    project: AIProjectClient,
    *,
    name: str,
    model: str,
    instructions: str,
):
    """Create the agent, or a new version of it if the name already exists."""
    return project.agents.create_version(
        agent_name=name,
        definition=PromptAgentDefinition(model=model, instructions=instructions),
    )


def chat(project: AIProjectClient, agent_name: str, turns: Iterable[str]) -> list[str]:
    """Run several user turns in ONE conversation and return the agent replies."""
    openai = get_openai_client(project, agent_name=agent_name)
    conversation = openai.conversations.create()
    replies: list[str] = []
    try:
        for text in turns:
            response = openai.responses.create(conversation=conversation.id, input=text)
            replies.append(response.output_text)
    finally:
        openai.conversations.delete(conversation.id)
    return replies


def delete_agent_version(project: AIProjectClient, name: str, version: str) -> None:
    project.agents.delete_version(agent_name=name, agent_version=version)
