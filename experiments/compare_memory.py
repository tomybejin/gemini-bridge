import json
import sys
import time
from pathlib import Path

sys.path.append("..")

import server

server.MODELS = ["gemini-3.8-flash"]
ANSWERS_FILE = Path("memory_answers.json")
SHORT = " Keep your whole answer under 150 words."

plans = json.loads(Path("plans.json").read_text(encoding="utf-8"))
answers = {}
if ANSWERS_FILE.exists():
    answers = json.loads(ANSWERS_FILE.read_text(encoding="utf-8"))


def ask(tool, *values):
    for attempt in range(1, 4):
        answer = tool(*values)
        if not answer.startswith("Gemini could not answer"):
            return answer
        print("Try", attempt, "failed:", answer[:300])
        time.sleep(60)
    raise SystemExit("Stopped. Run the program again to continue.")


for item in plans:
    if item["id"] in answers:
        continue

    goal = item["goal"] + SHORT
    topic = "plan " + item["id"]

    first = ask(server.review_with_gemini, item["plan"], goal, topic, 1)
    new_plan = ask(
        server.ask_gemini,
        f"Rewrite this plan so it follows the review. Under 120 words. "
        f"Return only the plan.\nPLAN: {item['plan']}\nREVIEW: {first}",
    )
    without = ask(server.review_with_gemini, new_plan, goal, topic + " no memory", 2)
    with_memory = ask(server.review_with_gemini, new_plan, goal, topic, 2)

    answers[item["id"]] = {
        "first": first,
        "new_plan": new_plan,
        "without": without,
        "with_memory": with_memory,
    }
    ANSWERS_FILE.write_text(json.dumps(answers, indent=2), encoding="utf-8")
    print("Plan", item["id"], "done")

print("Plans saved:", len(answers), "of", len(plans))
