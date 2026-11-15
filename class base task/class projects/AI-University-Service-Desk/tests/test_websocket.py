from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_websocket_connection():
    with client.websocket_connect("/ws/chat") as websocket:
        websocket.send_json({
            "type": "chat_message",
            "message": "Hello",
            "user_id": 1
        })

        response = websocket.receive_json()

        assert response["type"] in [
            "conversation_created",
            "agent_selected",
            "error"
        ]