# Exam domain map (AI-103, skills measured as of 2026-04-16)

Authority: [Study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103). Update this table when Microsoft revises the objectives.

| Domain | Weight | Where it lives | Status |
|---|---:|---|---|
| Plan and manage an Azure AI solution | 25-30% | `infra/`, `labs/d1_plan_manage/`, `src/ai103/auth.py`, `tracing.py` | infra + auth + tracing scaffolded |
| Implement generative AI and agentic solutions | 30-35% | `agents/`, `labs/d2_genai_agents/`, `src/ai103/agents.py`, `evaluation.py` | hello agent scaffolded |
| Implement computer vision solutions | 10-15% | `labs/d3_vision/` | not started |
| Implement text analysis solutions (incl. speech) | 10-15% | `labs/d4_text_speech/` | not started |
| Implement information extraction solutions | 10-15% | `labs/d5_extraction/` | not started |

## Suggested build order

Frequency of topics in the practice PDFs (rough keyword counts) shows agents, RAG and evaluation dominate, so build in this order:

1. `agents/01_hello_agent` - connect, keyless auth, versioned prompt agent, conversation.
2. Tools: function calling, then Azure AI Search / file search knowledge (RAG) -> `agents/02_*`, `labs/d2_*`.
3. Tracing + evaluation (relevance, groundedness, safety) -> `src/ai103/evaluation.py`.
4. Multi-agent orchestration and human-approval flows.
5. Content Understanding / Document Intelligence / AI Search ingestion -> `labs/d5_*`.
6. Vision, text analysis, speech labs.
7. Hardening: private networking, RBAC least privilege, quotas, CI/CD -> `labs/d1_*`.
