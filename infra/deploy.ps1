<#
.SYNOPSIS
  Provision the AI-103 Foundry environment and write ../.env. Run it yourself: it creates billable resources.

.EXAMPLE
  ./infra/deploy.ps1 -FoundryName ai103-foundry-mm01 -WhatIf     # preview only
  ./infra/deploy.ps1 -FoundryName ai103-foundry-mm01             # deploy
#>
[CmdletBinding()]
param(
  [Parameter(Mandatory)][string]$FoundryName,
  [string]$ResourceGroup = 'rg-ai103',
  [string]$Location = 'eastus',
  [switch]$WhatIf
)
$ErrorActionPreference = 'Stop'
$here = $PSScriptRoot

az account show --only-show-errors 1>$null 2>$null
if ($LASTEXITCODE -ne 0) { throw 'Not signed in. Run: az login' }
Write-Host "Subscription: $(az account show --query name -o tsv)"

az group create --name $ResourceGroup --location $Location --only-show-errors | Out-Null

$common = @(
  '--resource-group', $ResourceGroup,
  '--template-file', "$here/main.bicep",
  '--parameters', "foundryName=$FoundryName", "location=$Location"
)

if ($WhatIf) {
  az deployment group what-if @common
  return
}

$out = az deployment group create @common --query properties.outputs -o json | ConvertFrom-Json

$envFile = Join-Path (Split-Path $here -Parent) '.env'
@(
  "FOUNDRY_PROJECT_ENDPOINT=$($out.projectEndpoint.value)"
  "FOUNDRY_MODEL_DEPLOYMENT=$($out.modelDeployment.value)"
  "APPLICATIONINSIGHTS_CONNECTION_STRING=$($out.appInsightsConnectionString.value)"
) | Set-Content -Path $envFile -Encoding utf8
Write-Host "Wrote $envFile"

# Keyless auth: your signed-in user needs the Foundry User role on the project (Learn: role id below).
$me = az ad signed-in-user show --query id -o tsv
$scope = az cognitiveservices account show -n $FoundryName -g $ResourceGroup --query id -o tsv
az role assignment create --assignee-object-id $me --assignee-principal-type User `
  --role '53ca6127-db72-4b80-b1b0-d745d6d5456d' --scope $scope --only-show-errors | Out-Null
Write-Host 'Assigned Foundry User role to the current user.'
Write-Host 'Cleanup when finished: az group delete --name' $ResourceGroup '--yes --no-wait'
