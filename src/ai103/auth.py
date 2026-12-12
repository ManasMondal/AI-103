"""Keyless authentication only (exam objective: managed identity / keyless credentials).

Locally this resolves to your `az login` identity; in Azure it resolves to the managed
identity of the host (App Service, Container Apps, AKS, ...). No API keys are used.
"""

from __future__ import annotations

from azure.identity import DefaultAzureCredential


def get_credential() -> DefaultAzureCredential:
    return DefaultAzureCredential()
