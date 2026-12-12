import os

import pytest
from fastapi.testclient import TestClient

from agentic_reliability.app import create_app
from agentic_reliability.config import Settings


@pytest.mark.integration
def test_application_connects_to_postgresql() -> None:
    database_url = os.getenv("TEST_DATABASE_URL")
    if not database_url:
        pytest.skip("Set TEST_DATABASE_URL to run the PostgreSQL integration test")

    settings = Settings(_env_file=None, database_url=database_url)
    with TestClient(create_app(settings)) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "connected"}
