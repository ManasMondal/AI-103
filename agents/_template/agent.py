"""Template: copy this folder to agents/NN_my_agent/ and edit NAME / INSTRUCTIONS."""

from __future__ import annotations

from ai103.agents import chat, create_prompt_agent
from ai103.clients import get_project_client
from ai103.config import load_settings

NAME = "ai103-my-agent"
INSTRUCTIONS = "TODO: role, goal, tone, constraints."


def main() -> None:
    settings = load_settings()
    project = get_project_client(settings)
    agent = create_prompt_agent(
        project, name=NAME, model=settings.model_deployment, instructions=INSTRUCTIONS
    )
    print(f"Agent ready: {agent.name} v{agent.version}")
    print(chat(project, agent.name, ["Hello"])[0])


if __name__ == "__main__":
    main()
