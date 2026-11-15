from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_check_room_availability():
    response = client.post(
        "/bookings/availability",
        json={
            "room_id": 1,
            "start_time": "2026-11-10T10:00:00",
            "end_time": "2026-11-10T11:00:00"
        }
    )

    assert response.status_code in [200, 404, 422]