import json
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = "gemini-3.8-flash"
REVIEWS_FILE = Path("reviews.json")

drafts = json.loads(Path("drafts.json").read_text(encoding="utf-8"))
reviews = {}
if REVIEWS_FILE.exists():
    reviews = json.loads(REVIEWS_FILE.read_text(encoding="utf-8"))

client = genai.Client(
    http_options={"timeout": 120000, "retry_options": {"attempts": 1}}
)

for item in drafts:
    if item["id"] in reviews:
        continue

    prompt = f"""You are a strict but fair reviewer.
Goal: {item["task"]}
Work to review: {item["draft"]}

Give the 3 biggest problems, why each one matters, and how to fix it.
Say so if you are unsure. Do not praise."""

    for attempt in range(1, 4):
        try:
            interaction = client.interactions.create(model=MODEL, input=prompt)
            reviews[item["id"]] = interaction.output_text
            REVIEWS_FILE.write_text(json.dumps(reviews, indent=2), encoding="utf-8")
            print("Text", item["id"], "done")
            break
        except Exception as error:
            print("Text", item["id"], "try", attempt, "failed:", str(error)[:300])
            time.sleep(120)

    time.sleep(15)

print("Reviews saved:", len(reviews), "of", len(drafts))