import hmac
import os

import uvicorn
from starlette.responses import PlainTextResponse

import server

TOKEN = os.environ.get("BRIDGE_TOKEN", "")
if len(TOKEN) < 32:
    raise SystemExit("STOP: BRIDGE_TOKEN is missing or too short")


class CheckToken:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            headers = dict(scope["headers"])
            sent = headers.get(b"authorization", b"")
            expected = b"Bearer " + TOKEN.encode()
            if not hmac.compare_digest(sent, expected):
                refusal = PlainTextResponse("Not allowed", status_code=401)
                await refusal(scope, receive, send)
                return
        await self.app(scope, receive, send)


app = CheckToken(server.mcp.streamable_http_app(stateless_http=True, host="0.0.0.0"))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    uvicorn.run(app, host=os.environ.get("HOST", "127.0.0.1"), port=port)