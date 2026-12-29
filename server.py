from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from mcp.server import MCPServer

load_dotenv()

mcp = MCPServer("gemini-bridge")
MODELS = ["gemini-3.8-flash", "gemini-3.5-flash-lite"]

MAX_ROUNDS = 2
LOG_FILE = Path(__file__).parent / "log.txt"
MEMORY = {}

def save_log(prompt: str, answer: str) -> None:
    time = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"--- {time} ---\nASKED: {prompt}\nANSWER: {answer}\n\n")

def call_gemini(prompt: str) -> str:
    problems = []
    for model in MODELS:
        try:
            client = genai.Client(
                http_options={
                    "timeout": 30000,
                    "retry_options": {"attempts": 1}
                }
            )
            interaction = client.interactions.create(
                model=model,
                input=prompt,
            )
            answer = f"[{model}] {interaction.output_text}"
            save_log(prompt, answer)
            return answer
        except Exception as error:
            problems.append(f"{model}: {error}")
    answer = f"Gemini could not answer: " + " | ".join(problems)
    save_log(prompt, answer)
    return answer

@mcp.tool()
def ask_gemini(question: str) -> str:
    """Ask Google's Gemini a question and return its answer. Use it for a second opinion."""
    return call_gemini(question)


@mcp.tool()
def review_with_gemini(work: str, goal: str, topic: str, round_number: int) -> str:
    """Ask Gemini to criticize a piece of work. Use the same short topic name in every round. Start at round_number 1 and add 1 each time. Maximum 2 rounds, then let the user decide."""
    if round_number > MAX_ROUNDS:
        return "Round limit reached. Stop and let the user decide."

    if round_number == 1:
        MEMORY[topic] = "None. This is the first round."
    past = MEMORY.get(topic, "None. This is the first round.")

    prompt = f"""You are a strict but fair reviewer.
Goal: {goal}
Your earlier review: {past}
Work to review: {work}

Give the 3 biggest problems, why each one matters, and how to fix it.
If you change your earlier advice, write CHANGED MY MIND and explain why.
Say so if you are unsure. Do not praise."""
    answer = call_gemini(prompt)

    if not answer.startswith("Gemini could not answer"):
        MEMORY[topic] = answer
    return answer

if __name__ == "__main__":
    mcp.run()
