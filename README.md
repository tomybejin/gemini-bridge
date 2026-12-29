# gemini-bridge

A small MCP server that lets Claude ask Google's Gemini for a second opinion.

## What it does
- `ask_gemini`: asks Gemini a question
- `review_with_gemini`: asks Gemini to criticize a piece of work, 2 rounds maximum
- Tries a second model when the first one fails
- Keeps a private log in `log.txt`
- Keeps the API key in `.env`, outside the code
- Automated tests run on GitHub at every push

## Setup
1. Install uv, then run `uv sync`
2. Create a `.env` file with `GEMINI_API_KEY=your-key`
3. Test it with `uv run check.py`

## Known limits
- The free tier limits how many requests you can send
- Claude reports the round number itself, so the limit is a guide
- Tested on 20 short texts with 2 Gemini models: no clear improvement (alone 9, with Gemini 9, tie 2), see `EXPERIMENT.md`
- Gemini remembers its last review of the same topic, until the server restarts
- Memory test on 6 plans: no clear improvement (2 silent contradictions with and without memory)
- Next step: put the server online with Azure


