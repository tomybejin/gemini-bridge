from dotenv import load_dotenv
from google import genai
from mcp.server import MCPServer

load_dotenv()

mcp = MCPServer("gemini-bridge")
MODELS = ["gemini-3.8-flash", "gemini-3.5-flash-lite"]

@mcp.tool()
def ask_gemini(question: str) -> str:
    """Ask Google's Gemini a question and return its answer. Use it for a second opinion."""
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
                input=question,
            )
            return f"[{model}] {interaction.output_text}"
        except Exception as error:
            problems.append(f"{model}: {error}")
    return f"Gemini could not answer: " + " | ".join(problems)

if __name__ == "__main__":
    mcp.run()
