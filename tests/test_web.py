import os

os.environ["BRIDGE_TOKEN"] = "x" * 40

from starlette.testclient import TestClient

import web

LIST_TOOLS = {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}
ACCEPT = {"Accept": "application/json, text/event-stream"}


def test_no_token_is_refused():
    client = TestClient(web.app)
    answer = client.post("/mcp", json=LIST_TOOLS, headers=ACCEPT)
    assert answer.status_code == 401


def test_wrong_token_is_refused():
    client = TestClient(web.app)
    headers = ACCEPT | {"Authorization": "Bearer " + "y" * 40}
    answer = client.post("/mcp", json=LIST_TOOLS, headers=headers)
    assert answer.status_code == 401


def test_good_token_sees_the_tools():
    headers = ACCEPT | {"Authorization": "Bearer " + "x" * 40}
    with TestClient(web.app) as client:
        answer = client.post("/mcp", json=LIST_TOOLS, headers=headers)
    assert answer.status_code == 200
    assert "ask_gemini" in answer.text
    