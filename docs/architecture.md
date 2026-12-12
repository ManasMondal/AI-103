# Target architecture (grows with the labs)

```
Python app / agent (local now; Container Apps / App Service later)
  |  DefaultAzureCredential (az login locally, managed identity in Azure) - no keys
  v
Foundry project  https://<resource>.services.ai.azure.com/api/projects/<project>
  |- model deployment (gpt-5-mini, GlobalStandard)
  |- agents (versioned) + conversations + responses
  |- [later] tools: function calling, AI Search, Content Understanding
  v
Application Insights (traces: tokens, latency, tool calls)
```

Current resources are created by `infra/main.bicep`: Foundry resource (`kind: AIServices`, project management on, local auth disabled), project, model deployment, Log Analytics + Application Insights.

Decisions to revisit: private networking, CI/CD, quotas and cost caps, evaluation pipeline.
