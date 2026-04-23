import pytest
from fastapi.testclient import TestClient
from app.main import app
import app.routers.users as users_module

client = TestClient(app)

SEED_USERS = [u.model_copy() for u in users_module._USERS]


@pytest.fixture(autouse=True)
def reset_users():
    users_module._USERS[:] = [u.model_copy() for u in SEED_USERS]
    yield
    users_module._USERS[:] = [u.model_copy() for u in SEED_USERS]


def test_get_users_default():
    response = client.get("/users")
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert data["page"] == 1
    assert data["page_size"] == 20
    assert data["total"] == 7
    assert len(data["items"]) == 7
    assert data["has_next"] is False


def test_get_users_pagination():
    response = client.get("/users?page=2&page_size=3")
    assert response.status_code == 200
    data = response.json()
    assert data["page"] == 2
    assert data["page_size"] == 3
    assert len(data["items"]) == 3
    assert data["items"][0]["id"] == 4
    assert data["has_next"] is True


def test_get_users_last_page_partial():
    response = client.get("/users?page=3&page_size=3")
    assert response.status_code == 200
    data = response.json()
    assert len(data["items"]) == 1
    assert data["has_next"] is False


def test_get_users_beyond_last_page():
    response = client.get("/users?page=999")
    assert response.status_code == 200
    data = response.json()
    assert data["items"] == []
    assert data["total"] == 7
    assert data["has_next"] is False


def test_get_users_invalid_page():
    response = client.get("/users?page=0")
    assert response.status_code == 422


def test_get_users_page_size_too_large():
    response = client.get("/users?page_size=101")
    assert response.status_code == 422


def test_get_user_found():
    response = client.get("/users/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["name"] == "Alice Smith"
    assert data["email"] == "alice@example.com"


def test_get_user_not_found():
    response = client.get("/users/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_create_user():
    response = client.post("/users", json={"name": "Hank Green", "email": "hank@example.com"})
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 8
    assert data["name"] == "Hank Green"
    assert data["email"] == "hank@example.com"


def test_create_user_duplicate_email():
    response = client.post("/users", json={"name": "Alice Copy", "email": "alice@example.com"})
    assert response.status_code == 400
    assert response.json()["detail"] == "Email already exists"


def test_create_user_duplicate_email_case_insensitive():
    response = client.post("/users", json={"name": "Alice Copy", "email": "ALICE@EXAMPLE.COM"})
    assert response.status_code == 400
    assert response.json()["detail"] == "Email already exists"


def test_create_user_missing_fields():
    response = client.post("/users", json={"name": "No Email"})
    assert response.status_code == 422
    
def test_create_user_invalid_email():
    response = client.post("/users", json={"name": "Bad Email", "email": "not-an-email"})
    assert response.status_code == 422


def test_delete_user():
    response = client.delete("/users/1")
    assert response.status_code == 204
    assert client.get("/users/1").status_code == 404


def test_delete_user_not_found():
    response = client.delete("/users/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_delete_user_reduces_count():
    response = client.delete("/users/1")
    assert response.status_code == 204
    data = client.get("/users").json()
    assert data["total"] == 6


def test_delete_user_twice():
    client.delete("/users/1")
    response = client.delete("/users/1")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_delete_user_invalid_id():
    response = client.delete("/users/abc")
    assert response.status_code == 422
