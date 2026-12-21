def test_create_project_success(api, test_project):
    response = api.get_project(test_project["id"])

    assert response.status_code == 200
    assert response.json()["title"] == test_project["title"]


def test_create_project_without_title(api):
    response = api.create_project({})

    assert response.status_code >= 400


def test_update_project_success(api, test_project):
    new_title = "updated-" + test_project["title"]

    response = api.update_project(
        test_project["id"],
        {"title": new_title}
    )

    assert response.status_code == 200

    get_response = api.get_project(test_project["id"])

    assert get_response.status_code == 200
    assert get_response.json()["title"] == new_title


def test_update_nonexistent_project(api):
    response = api.update_project(
        "00000000-0000-0000-0000-000000000000",
        {"title": "New title"}
    )

    assert response.status_code >= 400


def test_get_project_success(api, test_project):
    response = api.get_project(test_project["id"])

    assert response.status_code == 200
    assert response.json()["id"] == test_project["id"]
    assert response.json()["title"] == test_project["title"]


def test_get_nonexistent_project(api):
    response = api.get_project(
        "00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code >= 400
