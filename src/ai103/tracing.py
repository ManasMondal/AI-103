"""Client-side tracing to Application Insights (exam: tracing, token analytics, latency).

Call ``enable_tracing()`` once at startup. It is a no-op when no connection string is set,
so labs run fine before Application Insights is connected.
"""

from __future__ import annotations

from ai103.config import Settings


def enable_tracing(settings: Settings) -> bool:
    if not settings.appinsights_connection_string:
        return False
    from azure.monitor.opentelemetry import configure_azure_monitor

    configure_azure_monitor(connection_string=settings.appinsights_connection_string)
    return True
