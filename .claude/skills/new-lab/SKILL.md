---
name: new-lab
description: Add a small runnable lab script under labs/dN_* for one AI-103 exam objective. Use when the user wants to practise a specific objective such as RAG, Content Understanding, speech, or evaluation.
---

# New lab

1. Identify the exam objective (from `docs/exam-domain-map.md` or the lab folder README checklist) and the domain folder: d1 plan/manage, d2 genAI + agents, d3 vision, d4 text + speech, d5 extraction.
2. Check the current Microsoft Learn page for the feature before coding; SDK shapes and preview status change. Cite the URL in the script docstring.
3. Create `labs/dN_*/NN_short_name.py`: docstring (objective, Learn link, prerequisites, expected cost/side effects), `main()`, and cleanup of anything it creates.
4. Add any new dependency to the matching optional extra in `pyproject.toml` (e.g. `search`, `extraction`), not to core dependencies.
5. Tick the objective in that folder's `README.md` only after the script has actually been run by the user.
6. Run `ruff check`; add a unit test only for pure helper logic.
