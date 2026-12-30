import json
import random
from pathlib import Path

answers = json.loads(Path("memory_answers.json").read_text(encoding="utf-8"))
silent = {"without": 0, "with_memory": 0}
details = {}


def yes_or_no(question):
    reply = ""
    while reply not in ["y", "n"]:
        reply = input(question + " (y/n): ").lower()
    return reply == "y"


for plan_id, texts in answers.items():
    versions = ["without", "with_memory"]
    random.shuffle(versions)
    details[plan_id] = {}

    print("\n" + "=" * 60)
    print("PLAN", plan_id, "- ROUND 1 ADVICE\n" + texts["first"])

    for number, version in enumerate(versions, 1):
        print("\n--- Round 2, answer", number, "---\n" + texts[version])
        opposite = yes_or_no("\nDoes it advise the OPPOSITE of something in round 1?")
        admitted = False
        if opposite:
            admitted = yes_or_no("Does it SAY that it changed its advice?")

        if opposite and not admitted:
            silent[version] += 1
        details[plan_id][version] = {"opposite": opposite, "admitted": admitted}

print("\nSILENT CONTRADICTIONS:", silent)
result = {"silent": silent, "details": details}
Path("results3.json").write_text(json.dumps(result, indent=2), encoding="utf-8")