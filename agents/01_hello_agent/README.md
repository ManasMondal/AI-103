# 01_hello_agent

Smallest end-to-end agent: creates a versioned prompt agent in your Foundry project, runs a
two-turn conversation (server-side history), then deletes the version (`--keep` to retain).

```powershell
az login
python agents/01_hello_agent/agent.py
```

Exam objectives touched: *Configure an application to connect to a Foundry project*, *Define
agent roles, goals, conversation-tracking approach*, keyless authentication.
