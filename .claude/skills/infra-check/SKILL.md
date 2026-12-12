---
name: infra-check
description: Validate the Bicep infra safely and report. Use before any deployment or after editing infra/, e.g. "check the infra" or "is main.bicep ready to deploy".
disable-model-invocation: true
---

# Infra check (report only)

Run, in order, and report each result:

1. `az bicep build --file infra/main.bicep --stdout` and confirm no errors or warnings.
2. Read `infra/main.bicep` and check: `disableLocalAuth: true`, `allowProjectManagement: true`, API versions against the current Microsoft Learn "Set up Microsoft Foundry resources" page, no secrets in outputs other than the App Insights connection string.
3. `az account show --query name -o tsv` to confirm which subscription a deploy would target.
4. If the user asks for a preview, run `./infra/deploy.ps1 -FoundryName <name> -WhatIf` (read-only). Never run it without `-WhatIf`.

Do not create, change or delete anything in Azure. Finish with a short ready / not-ready verdict and what is missing.
