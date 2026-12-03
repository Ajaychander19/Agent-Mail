from mcp.server import MCPServer
from gmail_connect import get_top_emails

mcp = MCPServer("agent-mail")


@mcp.tool()
def list_top_emails(count: int = 5) -> list[dict]:
    """Return the most recent Gmail messages with subject and sender."""
    return get_top_emails(count)


if __name__ == "__main__":
    mcp.run()
