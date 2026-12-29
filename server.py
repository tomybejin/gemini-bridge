from mcp.server import MCPServer

mcp = MCPServer("gemini-bridge")


@mcp.tool()
def say_hello(name: str) -> str:
    """Say hello to someone by name."""
    return f"Hello {name}, your MCP server works!"

if __name__ == "__main__":
    mcp.run()
    