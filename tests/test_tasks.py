from httpx import AsyncClient


async def _create_task(client: AsyncClient, **overrides) -> dict:
    payload = {"title": "Write tests", **overrides}
    resp = await client.post("/api/v1/tasks", json=payload)
    assert resp.status_code == 201
    return resp.json()


async def test_create_task(auth_client: AsyncClient):
    data = await _create_task(auth_client)
    assert data["title"] == "Write tests"
    assert data["status"] == "todo"
    assert data["priority"] == "medium"


async def test_list_tasks_pagination(auth_client: AsyncClient):
    for i in range(3):
        await _create_task(auth_client, title=f"Task {i}")
    resp = await auth_client.get("/api/v1/tasks?skip=0&limit=2")
    assert resp.status_code == 200
    assert len(resp.json()) == 2


async def test_filter_by_status(auth_client: AsyncClient):
    t = await _create_task(auth_client)
    await auth_client.patch(f"/api/v1/tasks/{t['id']}", json={"status": "done"})
    await _create_task(auth_client)
    resp = await auth_client.get("/api/v1/tasks?status=done")
    items = resp.json()
    assert len(items) == 1
    assert items[0]["status"] == "done"


async def test_patch_task(auth_client: AsyncClient):
    t = await _create_task(auth_client)
    resp = await auth_client.patch(
        f"/api/v1/tasks/{t['id']}",
        json={"title": "Updated", "priority": "high"},
    )
    assert resp.status_code == 200
    assert resp.json()["title"] == "Updated"
    assert resp.json()["priority"] == "high"


async def test_delete_task(auth_client: AsyncClient):
    t = await _create_task(auth_client)
    resp = await auth_client.delete(f"/api/v1/tasks/{t['id']}")
    assert resp.status_code == 204
    resp = await auth_client.get(f"/api/v1/tasks/{t['id']}")
    assert resp.status_code == 404


async def test_task_isolated_between_users(
    client: AsyncClient, auth_client: AsyncClient
):
    t = await _create_task(auth_client)

    await client.post(
        "/api/v1/users", json={"email": "other@b.com", "password": "secret123"}
    )
    login = await client.post(
        "/api/v1/auth/login",
        data={"username": "other@b.com", "password": "secret123"},
    )
    client.headers["Authorization"] = f"Bearer {login.json()['access_token']}"

    resp = await client.get(f"/api/v1/tasks/{t['id']}")
    assert resp.status_code == 404