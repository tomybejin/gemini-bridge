import json

with open("pairs2.json", encoding="utf-8") as file:
    pairs = json.load(file)

votes = {}

for pair in pairs:
    print("\nTASK:", pair["task"])
    print("\n--- Text A ---\n" + pair["A"])
    print("\n--- Text B ---\n" + pair["B"])

    vote = ""
    while vote not in ["A", "B", "0"]:
        vote = input("\nBetter text? A, B, or 0 for a tie: ").upper()

    votes[pair["id"]] = vote

with open("votes2.json", "w", encoding="utf-8") as file:
    json.dump(votes, file, indent=2)

print("\nVotes saved:", len(votes), "of", len(pairs))
print(votes)