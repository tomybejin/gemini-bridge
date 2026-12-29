from dotenv import load_dotenv
from google import genai

# load_dotenv()

client = genai.Client()

question = "In one sentence, what is a foam roller for?"

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input=question,
)

print(interaction.output_text)