from agentic_reliability.config import Settings


def test_settings_load_application_values_from_environment(monkeypatch) -> None:
    monkeypatch.setenv("APP_NAME", "Test Platform")
    monkeypatch.setenv("APP_ENVIRONMENT", "test")
    monkeypatch.setenv("APP_LOG_LEVEL", "DEBUG")
    monkeypatch.setenv("APP_DATABASE_URL", "sqlite:///test.db")

    settings = Settings(_env_file=None)

    assert settings.app_name == "Test Platform"
    assert settings.environment == "test"
    assert settings.log_level == "DEBUG"
    assert settings.database_url == "sqlite:///test.db"


def test_settings_have_local_development_defaults() -> None:
    settings = Settings(_env_file=None)

    assert settings.environment == "development"
    assert settings.database_url.startswith("postgresql+psycopg://")
