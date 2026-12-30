import server


def test_round_limit_stops_round_3():
    result = server.review_with_gemini("my plan", "my goal", "plan", 3)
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
    result = server.review_with_gemini("sell rollers", "earn trust", "rollers", 1)
    assert "sell rollers" in result
    assert "earn trust" in result


def test_gemini_remembers_round_1(monkeypatch):
    prompts = []

    def fake_call(prompt):
        prompts.append(prompt)
        return "Do not buy ads."

    monkeypatch.setattr(server, "call_gemini", fake_call)
    server.review_with_gemini("plan v1", "earn trust", "launch", 1)
    server.review_with_gemini("plan v2", "earn trust", "launch", 2)
    assert "Do not buy ads." not in prompts[0]
    assert "Do not buy ads." in prompts[1]


def test_topics_do_not_mix(monkeypatch):
    prompts = []

    def fake_call(prompt):
        prompts.append(prompt)
        return "Secret of topic one."

    monkeypatch.setattr(server, "call_gemini", fake_call)
    server.review_with_gemini("plan", "goal", "one", 1)
    server.review_with_gemini("plan", "goal", "two", 2)
    assert "Secret of topic one." not in prompts[1]