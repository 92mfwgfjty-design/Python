import pytest
from uuid import uuid4

from api_client import YouGileAPI


@pytest.fixture
def api():
    client = YouGileAPI()

    yield client

    client.session.close()


@pytest.fixture
def test_project(api):
    title = f"pytest-project-{uuid4()}"

    response = api.create_project({
        "title": title
    })

    assert response.status_code == 201, (
        f"Не удалось создать тестовый проект: {response.text}"
    )

    project_id = response.json()["id"]

    yield {
        "id": project_id,
        "title": title
    }

    cleanup_response = api.archive_project(project_id)

    assert cleanup_response.status_code == 200, (
        f"Не удалось удалить тестовый проект: {cleanup_response.text}"
    )
