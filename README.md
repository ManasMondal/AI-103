# AI-103 practice: agents on Microsoft Foundry (Python)

One repo: a shared core package (`src/ai103`), deployable agents (`agents/`), and small labs per exam domain (`labs/`). Exam date: 24 Dec 2026.

```
ref-questions-answers/  study guides (reference only); the practice PDFs are kept local and not in git
docs/                   domain map, error log, architecture
infra/                  Bicep + deploy.ps1 (Foundry, project, model, App Insights)
src/ai103/              config, keyless auth, clients, agent helpers, tracing, evaluation
agents/                 01_hello_agent, _template
labs/                   d1..d5 per exam domain
tests/                  pytest (no Azure needed)
```

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
pytest
```

## Provision Azure (creates billable resources; run it yourself)

```powershell
az login
./infra/deploy.ps1 -FoundryName <globally-unique-name> -WhatIf   # preview
./infra/deploy.ps1 -FoundryName <globally-unique-name>           # deploy, writes .env
```

Or deploy through GitHub Actions with keyless OIDC: see [docs/deploy-pipeline.md](docs/deploy-pipeline.md).

If you already have a Foundry project, skip this and copy `.env.example` to `.env`.
Clean up: `az group delete --name rg-ai103 --yes --no-wait`.

## Run the first agent

```powershell
python agents/01_hello_agent/agent.py
```

SDK note: this uses `azure-ai-projects` 2.x (Foundry projects "new" API), which is incompatible with 1.x examples you may find online.
