---
name: arch-diagram
description: Draw or update an architecture diagram as a draw.io file using the drawio MCP server. Use when the user asks for a diagram of the solution, an agent flow, a RAG pipeline, or the Azure layout.
---

# Architecture diagram

1. Read `docs/architecture.md` and any existing `docs/diagrams/*.drawio` so the diagram matches the real design (Python app, Foundry project, model deployment, agents, tools, App Insights, later AI Search / Content Understanding).
2. Use the `drawio` MCP tools to create or edit the diagram. Show identity (managed identity / `az login`) and data flow direction; label each box with the Azure service name.
3. Save to `docs/diagrams/<name>.drawio` (create the folder if missing). Keep one diagram per concern (overall architecture, RAG flow, agent orchestration).
4. Reference the file from `docs/architecture.md`. If the drawio tool cannot write files, output the diagram XML to the file with the Write tool instead.
5. Do not include real endpoints, subscription IDs or keys in labels.
