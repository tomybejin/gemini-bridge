from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

for model in client.models.list():
    if "gemini-3" in model.name:
        print(model.name)
        