# AI-103 practice: Python agents on Microsoft Foundry

Exam: AI-103 *Developing AI Apps and Agents on Azure*, 24 Dec 2026. Objectives and build order: @docs/exam-domain-map.md

## Layout
- `src/ai103/` shared core: `config`, `auth`, `clients`, `agents`, `tracing`, `evaluation`
- `agents/` deployable agents, one folder each (`01_hello_agent`, `_template`)
- `labs/d1..d5` small runnable scripts per exam domain
- `infra/` Bicep + `deploy.ps1` (Foundry resource, project, model, App Insights)
- `docs/` domain map, error log, architecture; `tests/` pytest, no live Azure
- `ref-questions-answers/` practice PDFs and study guides. Reference only.

## Commands (PowerShell, from repo root)
- Setup: `python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -e ".[dev]"`
- Check: `pytest`, `ruff check .`, `az bicep build --file infra/main.bicep`
- Run: `python agents/01_hello_agent/agent.py` (needs `az login` and `.env`)
- Containers: Podman (`podman`, `podman compose`), not Docker.

## Rules that matter
- `azure-ai-projects` is **2.x** (Foundry projects "new" API). 1.x examples online are incompatible.
- Keyless auth only, via `ai103.auth.get_credential()`. Never put API keys, connection strings or tokens in code, docs, `.env.example` or commits.
- Reuse the `ai103` core for clients and agents instead of rebuilding setup in labs.
- The PDF answer keys are unverified. Confirm every concept on Microsoft Learn and cite the page.
- Ask before anything that creates, changes or deletes Azure resources or role assignments (`infra/deploy.ps1`, `az ... create/delete`, `az role assignment`). Preview with `-WhatIf` first.
- Do not edit `ref-questions-answers/`.
- Keep tool and MCP use proportionate. GitHub MCP is read-write (limited by the PAT's permissions): ask before merging, deleting branches, or changing repo settings. Azure MCP runs `--read-only`.

## Planning in Azure DevOps
- Planning only (no code) lives in Azure DevOps org `ManasMondal1`, project `AI-103` (Basic process). Source stays in GitHub.
- Mapping: Epic = exam domain, Issue = lab or user story (tags `lab`, `story`, `demo`, `done-local`), Task = build/verify steps.
- Sprints: 1 (12-16 Dec), 2 (17-20 Dec), 3 (21-24 Dec, revision and exam). Wiki pages: Home, Requirements, Architecture, Lab-Catalog, Demo-Plan, Working-Agreements.
- Use the `az devops` / `az boards` CLI for ADO work; the ADO MCP server is not enabled. Ask before creating or changing work items. No secrets or exam questions in work items or wiki.

## Where to put things
- New agent: copy `agents/_template/`. New lab: `labs/dN_*/` with the objective it covers.
- Missed practice questions: `docs/error-log.md` (own rationale + Learn link).
- Diagrams: `docs/diagrams/*.drawio`.

Personal notes go in `CLAUDE.local.md` (gitignored). Path-specific rules are in `.claude/rules/`.
