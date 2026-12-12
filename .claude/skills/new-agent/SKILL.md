---
name: new-agent
description: Scaffold a new Foundry agent under agents/NN_name from agents/_template. Use when the user wants to create or start a new agent, e.g. "add a function-calling agent" or "new RAG agent".
---

# New agent

1. Ask for (or infer) the agent's role, goal, tools and which exam objective it practises (see `docs/exam-domain-map.md`). Keep the first version a plain prompt agent; add tools in a second step.
2. Pick the next number: list `agents/` and use the next `NN_` prefix with a short snake_case name.
3. Copy `agents/_template/` to `agents/NN_name/`. In `agent.py` set `NAME` (prefix `ai103-`) and `INSTRUCTIONS` (role, goal, constraints, tone).
4. Reuse `ai103.agents.create_prompt_agent` and `ai103.agents.chat`; do not rebuild client setup. Keep the cleanup behaviour of `01_hello_agent` (delete the version unless `--keep`).
5. Add `agents/NN_name/README.md`: purpose, objective covered, how to run, tools used.
6. Run `ruff check` and `pytest`. Do not run the agent against Azure unless the user asks; running creates a versioned agent in their project.
7. Add a row to `docs/exam-domain-map.md` status if it moves an objective forward.
