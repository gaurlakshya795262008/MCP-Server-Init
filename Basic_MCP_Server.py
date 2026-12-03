from fastmcp import FastMCP

mcp = FastMCP(
    name="Basis MCP Server"
    )

@mcp.tool
async def addition(a:int,b:int) ->int:
    """This would take two numbers and give their addition or sum"""
    return (a + b)


mcp.run(transport="streamable-http")









