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

## Configure or repair Azure OIDC trust

The managed identity needs a federated credential for **each** GitHub environment.
The issuer, audience and subject must match the token exactly; the environment
and deployment branch restrictions in GitHub do not create this Azure trust.

The failed preview run reported `AADSTS700213`: GitHub issued an immutable
subject containing both owner and repository IDs, but Azure found no matching
credential. Copy the `subject claim` from the `azure/login` log (not the token).
For this repository the format is:

```
repo:OWNER@OWNER_ID/REPOSITORY@REPOSITORY_ID:environment:foundry-preview
repo:OWNER@OWNER_ID/REPOSITORY@REPOSITORY_ID:environment:foundry-dev
```

Use the same prefix from the preview log for both subjects, changing only the
environment name for `foundry-dev`. Do not use the older name-only
`repo:OWNER/REPOSITORY:...` format. See
[Microsoft Learn: immutable GitHub subjects](https://learn.microsoft.com/en-us/entra/workload-id/workload-identities-github-immutable-subjects).

Inspect the existing credentials and, if the matching credentials are absent,
create them using unique names. These commands change Azure resources; review
the values and run them yourself in the subscription containing the identity:

```powershell
az identity federated-credential list --resource-group rg-ai103-ci --identity-name id-ai103-github -o json

$previewSubject = 'repo:OWNER@OWNER_ID/REPOSITORY@REPOSITORY_ID:environment:foundry-preview'
$devSubject = 'repo:OWNER@OWNER_ID/REPOSITORY@REPOSITORY_ID:environment:foundry-dev'

az identity federated-credential create --resource-group rg-ai103-ci --identity-name id-ai103-github `
  --name github-preview-immutable --issuer 'https://token.actions.githubusercontent.com' `
  --audiences 'api://AzureADTokenExchange' --subject $previewSubject
az identity federated-credential create --resource-group rg-ai103-ci --identity-name id-ai103-github `
  --name github-dev-immutable --issuer 'https://token.actions.githubusercontent.com' `
  --audiences 'api://AzureADTokenExchange' --subject $devSubject
```

Replace the placeholders before running the create commands. If a credential
already matches, don't create a duplicate; if a proposed name is already in
use, choose another name. After the new trust propagates, rerun the workflow
and verify both logins before removing any obsolete credentials. The deploy
job still requires approval.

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
