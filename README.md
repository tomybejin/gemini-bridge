# gemini-bridge

A small MCP server that lets Claude ask Google's Gemini for a second opinion.

## What it does
- Gives Claude one tool, `ask_gemini`
- Returns a clear message when Gemini fails
- Limits waiting time and retries
- Keeps the API key in `.env`, outside the code

## Setup
1. Install uv, then run `uv sync`
2. Create a `.env` file with `GEMINI_API_KEY=your-key`
3. Test it with `uv run check.py`

## Known limits
- Gemini can be overloaded and return a 503 error
- Next step: a fallback model