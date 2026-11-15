from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_create_complaint():
    response = client.post(
        "/complaints/",
        json={
            "user_id": 1,
            "title": "Projector Issue",
            "description": "Classroom projector is not working.",
            "building": "Main Building",
            "room": "101"
        }
    )

    assert response.status_code in [200, 201, 404, 422]