from dotenv import load_dotenv
from google import genai
from mcp.server import MCPServer

load_dotenv()

mcp = MCPServer("gemini-bridge")

@mcp.tool()
def ask_gemini(question: str) -> str:
    """Ask Google's Gemini a question and return its answer. Use it for a second opinion."""
    try:
        client = genai.Client(
            http_options={
                "timeout": 70000,
                "retry_options": {"attempts": 2}
            }
        )
        interaction = client.interactions.create(
            model="gemini-3.8-flash",
            input=question,
        )
        return interaction.output_text
    except Exception as error:
        return f"Gemini could not answer: {error}"

if __name__ == "__main__":
    mcp.run()
