import uuid

from conftest import unique_title

OK_STATUSES = (200, 201)
# Yougile отдаёт 400 на «Invalid project id»
# и 404 на несуществующий id
NOT_FOUND_STATUSES = (400, 404)


# ---------- [POST] /api-v2/projects ----------

def test_create_project_positive(api_client, created_projects):
    title = unique_title()

    response = api_client.create_project({"title": title})
    assert response.status_code in OK_STATUSES, response.text

    project_id = response.json()["id"]
    created_projects.append(project_id)
    assert project_id

    # проект действительно создан
    check = api_client.get_project(project_id)
    assert check.status_code == 200
    assert check.json()["title"] == title


def test_create_project_negative_no_title(api_client, created_projects):
    # обязательное поле title не передаём — API должен отклонить запрос
    response = api_client.create_project({"something_else": "value"})
    assert response.status_code == 400, response.text


# ---------- [PUT] /api-v2/projects/{id} ----------

def test_update_project_positive(api_client, created_projects):
    old_title = unique_title()
    project_id = api_client.create_project({"title": old_title}).json()["id"]
    created_projects.append(project_id)

    new_title = unique_title("renamed")
    response = api_client.update_project(project_id, {"title": new_title})
    assert response.status_code in OK_STATUSES, response.text

    check = api_client.get_project(project_id)
    assert check.status_code == 200
    assert check.json()["title"] == new_title


def test_update_project_negative_unknown_id(api_client):
    fake_id = str(uuid.uuid4())
    response = api_client.update_project(fake_id, {"title": unique_title()})
    assert response.status_code in NOT_FOUND_STATUSES, response.text


# ---------- [GET] /api-v2/projects/{id} ----------


def test_get_project_positive(api_client, created_projects):
    title = unique_title()
    project_id = api_client.create_project({"title": title}).json()["id"]
    created_projects.append(project_id)

    response = api_client.get_project(project_id)
    assert response.status_code == 200

    body = response.json()
    assert body["id"] == project_id
    assert body["title"] == title


def test_get_project_negative_unknown_id(api_client):
    fake_id = str(uuid.uuid4())
    response = api_client.get_project(fake_id)
    assert response.status_code in NOT_FOUND_STATUSES, response.text
