import server


def test_round_limit_stops_round_3():
    result = server.review_with_gemini("my plan", "my goal",3)
    assert result == "Round limit reached. Stop and let the user decide."


def test_ask_gemini_sends_the_question(monkeypatch):
    def fake_call(prompt):
        return "Gemini received: " + prompt

    monkeypatch.setattr(server, "call_gemini", fake_call)
    assert server.ask_gemini("Hello?") == "Gemini received: Hello?"


def test_review_includes_plan_and_goal(monkeypatch):
    def fake_call(prompt):
        return prompt

    monkeypatch.setattr(server, "call_gemini", fake_call)
    result = server.review_with_gemini("sell rollers", "earn trust", 1)
    assert "sell rollers" in result
    assert "earn trust" in result
    