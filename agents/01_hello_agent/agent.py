"""Hello agent: create a prompt agent in Foundry, hold a 2-turn conversation, clean up.

Run:  python agents/01_hello_agent/agent.py [--keep]
Proves that endpoint, keyless auth and the model deployment all work.
"""

from __future__ import annotations

import argparse

from ai103.agents import chat, create_prompt_agent, delete_agent_version
from ai103.clients import get_project_client
from ai103.config import load_settings
from ai103.tracing import enable_tracing

AGENT_NAME = "ai103-hello-agent"
INSTRUCTIONS = "You are a concise assistant that answers general-knowledge questions."


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--keep", action="store_true", help="keep the agent version afterwards")
    args = parser.parse_args()

    settings = load_settings()
    enable_tracing(settings)
    project = get_project_client(settings)

    agent = create_prompt_agent(
        project, name=AGENT_NAME, model=settings.model_deployment, instructions=INSTRUCTIONS
    )
    print(f"Agent ready: {agent.name} v{agent.version}")
    try:
        questions = ["What is the size of France in square miles?", "And what is the capital city?"]
        for q, a in zip(questions, chat(project, agent.name, questions), strict=True):
            print(f"\nUser : {q}\nAgent: {a}")
    finally:
        if not args.keep:
            delete_agent_version(project, agent.name, agent.version)
            print("\nAgent version deleted.")


if __name__ == "__main__":
    main()
