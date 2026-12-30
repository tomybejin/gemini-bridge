import json
import random

with open("pairs.json", encoding="utf-8") as file:
    pairs = json.load(file)

scores = {"alone": 0, "with_gemini": 0, "tie": 0}

for pair in pairs:
    versions = ["alone", "with_gemini"]
    random.shuffle(versions)

    print("\nTASK:", pair["task"])
    print("\n--- Text 1 ---\n" + pair[versions[0]])
    print("\n--- Text 2 ---\n" + pair[versions[1]])

    vote = ""
    while vote not in ["1", "2", "0"]:
        vote = input("\nBetter text? 1, 2, or 0 for a tie: ")

    if vote == "0":
        scores["tie"] += 1
    else:
        winner = versions[int(vote) - 1]
        scores[winner] += 1

print("\nRESULTS:", scores)
with open("results.json", "w", encoding="utf-8") as file:
    json.dump(scores, file, indent=2)