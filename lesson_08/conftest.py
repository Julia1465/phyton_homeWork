import uuid

import pytest
import requests

from config import API_KEY, BASE_URL
from yougile_api import YougileProjectsPage


def unique_title(prefix: str = "autotest") -> str:
    """Уникальное название проекта: тесты можно запускать многократно."""
    return f"{prefix} {uuid.uuid4()}"


@pytest.fixture(scope="session")
def api_client() -> YougileProjectsPage:
    return YougileProjectsPage(BASE_URL, API_KEY)


@pytest.fixture
def created_projects(api_client):
    """Собирает id созданных тестами проектов и удаляет их после прогона."""
    ids: list[str] = []
    yield ids
    for project_id in ids:
        try:
            api_client.delete_project(project_id)
        except requests.RequestException:
            # очистка не должна ронять тест, если сеть уже недоступна
            pass
