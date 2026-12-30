import hashlib
import json
from pathlib import Path

SEAL = "9f1c2bc1849ab17dd2e20a8535d0bd9d15a0530dc468ba6af6a90fd7cf166ae4"

key_bytes = Path("key2.json").read_bytes()
if hashlib.sha256(key_bytes).hexdigest() != SEAL:
    raise SystemExit("STOP: the answer key was changed")
print("Seal OK: the answer key was not changed")

key = json.loads(key_bytes)
votes = json.loads(Path("votes2.json").read_text(encoding="utf-8"))

scores = {"alone": 0, "with_gemini": 0, "tie": 0}

for text_id, vote in votes.items():
    if vote == "0":
        winner = "tie"
    else:
        winner = key[text_id][vote]
    scores[winner] += 1
    print("Text", text_id, "->", winner)

print("\nRESULTS:", scores)
Path("results2.json").write_text(json.dumps(scores, indent=2), encoding="utf-8")