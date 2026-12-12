---
paths:
  - "agents/**"
  - "labs/**"
  - "src/**"
  - "tests/**"
---

# Python rules (agents, labs, core)

- SDK: `azure-ai-projects` 2.x. Pattern: `AIProjectClient(endpoint, credential)` -> `project.agents.create_version(agent_name=..., definition=PromptAgentDefinition(model=..., instructions=...))` -> `project.get_openai_client(agent_name=...)` -> `conversations.create()` + `responses.create(conversation=...)`.
- Get clients and credentials from `ai103.clients` / `ai103.auth`; read settings from `ai103.config.load_settings()`. Do not hard-code endpoints or deployment names.
- Each lab is a small runnable script named for the exam objective it covers, with the objective in its module docstring.
- Clean up cloud resources a script creates (delete agent versions, conversations) unless a `--keep` flag is passed.
- Unit tests must not call Azure; mock the client or test pure helpers. Live checks are separate scripts.
- Line length 100, `ruff` clean.
