from httpx import AsyncClient


async def test_register_ok(client: AsyncClient):
    resp = await client.post(
        "/api/v1/users",
        json={"email": "a@b.com", "password": "secret123"},
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["email"] == "a@b.com"
    assert "password" not in data
    assert "hashed_password" not in data


async def test_register_duplicate(client: AsyncClient):
    payload = {"email": "dup@b.com", "password": "secret123"}
    await client.post("/api/v1/users", json=payload)
    resp = await client.post("/api/v1/users", json=payload)
    assert resp.status_code == 400


async def test_login_ok(client: AsyncClient):
    await client.post(
        "/api/v1/users", json={"email": "u@b.com", "password": "secret123"}
    )
    resp = await client.post(
        "/api/v1/auth/login",
        data={"username": "u@b.com", "password": "secret123"},
    )
    assert resp.status_code == 200
    assert "access_token" in resp.json()


async def test_login_wrong_password(client: AsyncClient):
    await client.post(
        "/api/v1/users", json={"email": "w@b.com", "password": "secret123"}
    )
    resp = await client.post(
        "/api/v1/auth/login",
        data={"username": "w@b.com", "password": "wrong"},
    )
    assert resp.status_code == 401


async def test_tasks_requires_auth(client: AsyncClient):
    resp = await client.get("/api/v1/tasks")
    assert resp.status_code == 401