# gemini-bridge

An MCP server that lets Claude ask Google's Gemini for a second opinion.

## Why?
One AI can be confidently wrong. This lets a second one check its work, and I measured whether that helps.

## Results
| Test | Result |
|---|---|
| 10 short texts, gemini-3.5-flash-lite | Alone 5, with Gemini 4, tie 1 |
| 10 short texts, gemini-3.8-flash | Alone 4, with Gemini 5, tie 1 |
| 6 plans, with and without memory | 2 silent contradictions each |

No clear improvement so far. The rules were written before the results: see [EXPERIMENT.md](experiments/EXPERIMENT.md).

## What it does
- `ask_gemini`: asks Gemini a question
- `review_with_gemini`: asks Gemini to criticize a piece of work, 2 rounds maximum
- Remembers its last review of the same topic, until the server restarts
- Tries a second model when the first one fails
- Keeps a private log in `log.txt` and the API key in `.env`
- Runs automated tests on GitHub at every push

## Setup
1. Install uv, then run `uv sync`
2. Create a `.env` file with `GEMINI_API_KEY=your-key`
3. Test it with `uv run check.py`

## Folders
- `server.py`: the MCP server
- `web.py`: the online version, with the token check
- `Dockerfile`: how the container is built
- `tests`: automated tests
- `experiments`: rules, data and programs (run them from inside this folder)
- `lessons`: small practice files

## Known limits
- The free tier limits how many requests you can send
- Claude reports the round number itself, so the limit is a guide
- Small tests with one judge

## Online version
The server also runs online in Azure Container Apps (Toronto region).
- GitHub Actions builds the container and publishes it
- Every request needs a secret token. Without it, the server answers `401`
- It sleeps when nobody uses it, to keep the cost low
- Gemini's memory is lost when the server sleeps or restarts

Built with AI guidance while learning.


