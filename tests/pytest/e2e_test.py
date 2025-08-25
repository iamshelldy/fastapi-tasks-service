from uuid import UUID

import pytest

from app.dependencies import get_uow
from app.main import app
from tests.pytest.fixtures import (client, init_db, override_dependencies,
                                   setup_db_state)


@pytest.mark.asyncio
async def test_post_with_correct_data(client):
    async for uow in app.dependency_overrides[get_uow]():
        await setup_db_state(uow, tasks=[])

    test_data = {"title": "12345", "description": "23456", "status": "создано"}

    response = await client.post("/tasks", json=test_data)
    assert response.status_code == 201
    data = response.json()
    assert isinstance(data, dict)
    assert "id" in data
    data.pop("id")
    data.pop("created_at")
    assert data == test_data


@pytest.mark.asyncio
async def test_post_with_invalid_data(client):
    async for uow in app.dependency_overrides[get_uow]():
        await setup_db_state(uow, tasks=[])

    test_data = {"title": "12345", "status": "создано"}

    response = await client.post("/tasks", json=test_data)
    assert response.status_code == 422
    data = response.json()
    assert data == {
        'detail': [
            {
                'type': 'missing',
                'loc': ['body', 'description'],
                'msg': 'Field required',
                'input': {'title': '12345', 'status': 'создано'}
            }
        ]
    }


@pytest.mark.asyncio
async def test_get_empty_tasks_list(client):
    async for uow in app.dependency_overrides[get_uow]():
        await setup_db_state(uow, tasks=[])

    response = await client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert data == []


@pytest.mark.asyncio
async def test_get_tasks_list(client):
    async for uow in app.dependency_overrides[get_uow]():
        await setup_db_state(uow, tasks=[
            {"title": "12345","description": "23456", "status": "создано"},
            {"title": "23456","description": "34567", "status": "создано"},
            {"title": "45456","description": "32443", "status": "создано"},
        ])
    response = await client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 3


@pytest.mark.asyncio
async def test_get_task_by_correct_id(client):
    async for uow in app.dependency_overrides[get_uow]():
        await setup_db_state(uow, tasks=[
            {
                "title": "12345","description": "23456", "status": "создано",
                "id": UUID("f2a3f1e0-cfc2-4a42-a332-e24e611e9f1a"),
            }
        ])

    expected_value = {
        "title": "12345", "description": "23456", "status": "создано",
    }

    response = await client.get("/tasks/f2a3f1e0-cfc2-4a42-a332-e24e611e9f1a")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "id" in data
    data.pop("id")
    assert "created_at" in data
    data.pop("created_at")
    assert data == expected_value


@pytest.mark.asyncio
async def test_get_task_by_invalid_id(client):
    async for uow in app.dependency_overrides[get_uow]():
        await setup_db_state(uow, tasks=[])

    response = await client.get("/tasks/f2a3f1e0-cfc2-4a42-a332-e24e611e9f1a")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_patch_task_by_correct_id(client):
    async for uow in app.dependency_overrides[get_uow]():
        await setup_db_state(uow, tasks=[
            {
                "title": "12345","description": "23456", "status": "создано",
                "id": UUID("a2a3f1e0-cfc2-4a42-a332-e24e611e9f1a"),
            },
        ])

    response = await client.patch(
        "/tasks/a2a3f1e0-cfc2-4a42-a332-e24e611e9f1a",
        json={"status": "завершено", "title": "title"},
    )
    assert response.status_code == 200

    response = await client.get("/tasks/a2a3f1e0-cfc2-4a42-a332-e24e611e9f1a")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert data["title"] == "title"
    assert data["status"] == "завершено"


@pytest.mark.asyncio
async def test_patch_task_by_invalid_id(client):
    async for uow in app.dependency_overrides[get_uow]():
        await setup_db_state(uow, tasks=[])

    response = await client.patch(
        "/tasks/a2a3f1e0-cfc2-4a42-a332-e24e611e9f1a",
        json={"status": "завершено", "title": "title"},
    )
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_put_task_by_correct_id(client):
    async for uow in app.dependency_overrides[get_uow]():
        await setup_db_state(uow, tasks=[
            {
                "title": "12345","description": "23456", "status": "создано",
                "id": UUID("a2a3f1e0-cfc2-4a42-a332-e24e611e9f1a"),
            }
        ])

    response = await client.patch(
        "/tasks/a2a3f1e0-cfc2-4a42-a332-e24e611e9f1a",
        json={
            "description": "description", "status": "завершено",
            "title": "title",
        },
    )
    assert response.status_code == 200

    response = await client.get("/tasks/a2a3f1e0-cfc2-4a42-a332-e24e611e9f1a")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert data["title"] == "title"
    assert data["status"] == "завершено"
    assert data["description"] == "description"


@pytest.mark.asyncio
async def test_put_task_by_invalid_id(client):
    async for uow in app.dependency_overrides[get_uow]():
        await setup_db_state(uow, tasks=[])

    response = await client.patch(
        "/tasks/a2a3f1e0-cfc2-4a42-a332-e24e611e9f1a",
        json={
            "description": "description", "status": "завершено",
            "title": "title",
        },
    )
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_delete_task_by_correct_id(client):
    async for uow in app.dependency_overrides[get_uow]():
        await setup_db_state(uow, tasks=[
            {
                "title": "12345","description": "23456", "status": "создано",
                "id": UUID("a2a3f1e0-cfc2-4a42-a332-e24e611e9f1a"),
            }
        ])

    response = await client.delete(
        "/tasks/a2a3f1e0-cfc2-4a42-a332-e24e611e9f1a",
    )
    assert response.status_code == 200

    response = await client.get("/tasks/f2a3f1e0-cfc2-4a42-a332-e24e611e9f1a")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_delete_task_by_invalid_id(client):
    async for uow in app.dependency_overrides[get_uow]():
        await setup_db_state(uow, tasks=[])

    response = await client.delete(
        "/tasks/a2a3f1e0-cfc2-4a42-a332-e24e611e9f1a",
    )
    assert response.status_code == 404
