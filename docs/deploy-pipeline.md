# Deploy pipeline (GitHub Actions to Azure, keyless)

Workflow: `.github/workflows/deploy-foundry.yml` (manual: Actions > Deploy Foundry > Run workflow).

```
preview (what-if)  ->  deploy (needs approval)  ->  hello-agent
env foundry-preview    env foundry-dev               env foundry-dev
```

## How it signs in

The workflow logs in to Azure with OIDC. No secret is stored in GitHub or in this repo.

- Identity: user-assigned managed identity `id-ai103-github` in resource group `rg-ai103-ci`.
  A managed identity is used because this tenant does not let users register Entra apps.
- Two federated credentials trust GitHub environments `foundry-preview` and `foundry-dev` of this repo.
  This repo uses GitHub's **immutable OIDC subject** (owner and repo IDs, not names), so each credential's subject is
  `repo:ManasMondal@14108213/AI-103@1493394705:environment:<env>`. Check the current prefix with
  `GET /repos/ManasMondal/AI-103/actions/oidc/customization/sub` (`sub_claim_prefix`). A mismatch fails login with `AADSTS700213`.
- Roles, scoped to resource group `rg-ai103` only: **Contributor** (deploy Bicep) and **Foundry User** (create agents).
- The identity lives in its own resource group, so deleting `rg-ai103` never removes it.

## One-time setup in GitHub (UI)

Settings > Environments:

1. New environment `foundry-preview`. Deployment branches: selected branches > `main`.
2. New environment `foundry-dev`. Required reviewers: yourself. Deployment branches: `main` only.
3. In **each** environment add three variables (not secrets; they are identifiers):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`.
   Get the values with the commands below and keep them out of the repo and chat.

```powershell
az identity show -g rg-ai103-ci -n id-ai103-github --query clientId -o tsv
az account show --query "{tenant:tenantId, subscription:id}" -o json
```

## Run

1. Merge the workflow to `main` (it can only be dispatched from the default branch).
2. Actions > Deploy Foundry > Run workflow. Keep the default name or choose a globally unique one.
3. Read the what-if output, then approve the `foundry-dev` deployment.

## Clean up

```powershell
az group delete --name rg-ai103 --yes --no-wait
# Foundry accounts are soft-deleted: purge the name so it can be reused
az cognitiveservices account purge --location eastus --resource-group rg-ai103 --name ai103-foundry-mm01
```

The role assignments sit on `rg-ai103`; after deleting it, re-run the two `az role assignment create` commands
for the identity when the group is recreated.
