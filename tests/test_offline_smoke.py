"""Exercise the documented AI workflows with the default offline provider (#44)."""

import json
from io import BytesIO
from unittest.mock import Mock

from app.services.providers import AnthropicProvider, OpenAIProvider


def test_default_ai_workflows_stay_offline(client, make_user, login, monkeypatch):
    # Exercise fallback selection, without explicitly selecting the mock provider.
    for name in ("LLM_PROVIDER", "OPENAI_API_KEY", "ANTHROPIC_API_KEY"):
        monkeypatch.delenv(name, raising=False)

    network = Mock(side_effect=AssertionError("Offline workflows must not use the network"))
    monkeypatch.setattr(OpenAIProvider, "__init__", network)
    monkeypatch.setattr(AnthropicProvider, "__init__", network)
    monkeypatch.setattr("requests.sessions.Session.__init__", network)
    monkeypatch.setattr("requests.sessions.Session.request", network)
    monkeypatch.setattr("socket.create_connection", network)

    make_user()
    login()
    conversation = client.post("/chat/conversations", json={"title": "Offline smoke"})
    assert conversation.status_code == 201
    conversation_id = conversation.get_json()["id"]

    chat = client.post(
        f"/chat/conversations/{conversation_id}/stream",
        json={"content": "Explain a Python function"},
    )
    assert chat.status_code == 200
    assert chat.mimetype == "text/event-stream"
    events = [
        json.loads(line.removeprefix("data: "))
        for line in chat.get_data(as_text=True).splitlines()
        if line.startswith("data: ")
    ]
    assert any(event["type"] == "done" for event in events)
    assert not any(event["type"] == "error" for event in events)
    streamed = "".join(event["content"] for event in events if event["type"] == "token")
    assert "mock assistant response" in streamed.lower()
    history = client.get(f"/chat/conversations/{conversation_id}").get_json()["messages"]
    assert [message["role"] for message in history] == ["user", "assistant"]
    assert "mock assistant response" in history[-1]["content"].lower()

    generated = client.post(
        "/tools/generate",
        json={"description": "Write a Python add function", "language": "python"},
    )
    assert generated.status_code == 200
    assert generated.get_json()["language"] == "python"
    assert "mock assistant response" in generated.get_json()["result"].lower()

    analyzed = client.post(
        "/tools/analyze",
        data={"file": (BytesIO(b"def add(a, b):\n    return a + b\n"), "calc.py")},
        content_type="multipart/form-data",
    )
    assert analyzed.status_code == 200
    assert analyzed.get_json()["filename"] == "calc.py"
    assert "mock assistant response" in analyzed.get_json()["result"].lower()
    # Routes can catch provider errors, so also check attempts that were swallowed.
    network.assert_not_called()
