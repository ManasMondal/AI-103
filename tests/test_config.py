import pytest

from ai103.config import ConfigError, load_settings

GOOD = "https://res1.services.ai.azure.com/api/projects/proj1"


def _env(monkeypatch, endpoint=GOOD, model="gpt-5-mini", conn=None):
    for k, v in {
        "FOUNDRY_PROJECT_ENDPOINT": endpoint,
        "FOUNDRY_MODEL_DEPLOYMENT": model,
        "APPLICATIONINSIGHTS_CONNECTION_STRING": conn,
    }.items():
        if v is None:
            monkeypatch.delenv(k, raising=False)
        else:
            monkeypatch.setenv(k, v)


def test_valid(monkeypatch):
    _env(monkeypatch, endpoint=GOOD + "/")
    s = load_settings(load_env_file=False)
    assert s.project_endpoint == GOOD
    assert s.model_deployment == "gpt-5-mini"
    assert s.appinsights_connection_string is None


@pytest.mark.parametrize("bad", ["", "http://x.services.ai.azure.com/api/projects/p", "https://example.com"])
def test_bad_endpoint(monkeypatch, bad):
    _env(monkeypatch, endpoint=bad)
    with pytest.raises(ConfigError):
        load_settings(load_env_file=False)


def test_missing_model(monkeypatch):
    _env(monkeypatch, model="")
    with pytest.raises(ConfigError):
        load_settings(load_env_file=False)
