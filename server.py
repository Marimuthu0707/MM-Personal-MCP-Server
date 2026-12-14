from mcp.server.fastmcp import FastMCP

mcp = FastMCP("MM Personal MCP Server")

@mcp.tool()
def say_hello(name: str) -> str:
    """Say hello to a user."""
    return f"Hello {name}! Welcome to MM Personal MCP Server!"

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

if __name__ == "__main__":
    mcp.run(transport="streamable-http")