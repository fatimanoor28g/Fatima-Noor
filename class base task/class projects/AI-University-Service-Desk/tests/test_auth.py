from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_register_user():
    response = client.post(
        "/auth/register",
        json={
            "name": "Test Student",
            "email": "teststudent@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code in [200, 201, 400]


def test_login_invalid_credentials():
    response = client.post(
        "/auth/login",
        json={
            "email": "wronguser@example.com",
            "password": "WrongPassword123"
        }
    )

    assert response.status_code in [400, 401, 422]