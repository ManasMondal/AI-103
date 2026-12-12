---
paths:
  - "infra/**"
---

# Infra rules (Bicep + deploy.ps1)

- Keyless by default: keep `disableLocalAuth: true` on the Foundry resource; use managed identity and RBAC (role IDs, not names: Foundry User `53ca6127-db72-4b80-b1b0-d745d6d5456d`).
- No secrets in templates, parameters or outputs, except the Application Insights connection string that `deploy.ps1` writes to the gitignored `.env`.
- Verify resource types and API versions against Microsoft Learn ("Set up Microsoft Foundry resources") when editing; they change.
- Always `az bicep build --file infra/main.bicep` after an edit, and preview with `deploy.ps1 -WhatIf` before any deploy.
- Never run a deployment, group create/delete or role assignment without asking the user first.
