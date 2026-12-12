// Foundry resource + project + one model deployment + Application Insights.
// Mirrors the Learn quickstart "Set up Microsoft Foundry resources" (Azure CLI tab).
targetScope = 'resourceGroup'

@description('Globally unique name; also used as the custom subdomain of the endpoint.')
param foundryName string

@description('Foundry project name.')
param projectName string = 'ai103-project'

param location string = resourceGroup().location

@description('Deployment name used by code (FOUNDRY_MODEL_DEPLOYMENT).')
param modelDeploymentName string = 'gpt-5-mini'
param modelName string = 'gpt-5-mini'
param modelVersion string = '2025-08-07'

@description('Thousands of tokens per minute.')
param modelCapacity int = 10

param modelSkuName string = 'GlobalStandard'

resource foundry 'Microsoft.CognitiveServices/accounts@2025-06-01' = {
  name: foundryName
  location: location
  kind: 'AIServices'
  sku: {
    name: 'S0'
  }
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    allowProjectManagement: true
    customSubDomainName: foundryName
    publicNetworkAccess: 'Enabled' // tighten with private endpoints in labs/d1_plan_manage
    disableLocalAuth: true // keyless only: Entra ID / managed identity
  }
}

resource project 'Microsoft.CognitiveServices/accounts/projects@2025-06-01' = {
  parent: foundry
  name: projectName
  location: location
  identity: {
    type: 'SystemAssigned'
  }
  properties: {}
}

resource model 'Microsoft.CognitiveServices/accounts/deployments@2025-06-01' = {
  parent: foundry
  name: modelDeploymentName
  sku: {
    name: modelSkuName
    capacity: modelCapacity
  }
  properties: {
    model: {
      format: 'OpenAI'
      name: modelName
      version: modelVersion
    }
  }
}

resource logs 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
  name: '${foundryName}-logs'
  location: location
  properties: {
    sku: {
      name: 'PerGB2018'
    }
    retentionInDays: 30
  }
}

resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: '${foundryName}-appi'
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logs.id
  }
}

output projectEndpoint string = 'https://${foundryName}.services.ai.azure.com/api/projects/${projectName}'
output modelDeployment string = model.name
output appInsightsConnectionString string = appInsights.properties.ConnectionString
