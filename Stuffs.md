## Creating the first MCP Server

```python
from fastmcp import FastMCP

mcp = FastMCP(
    name="My First Server"
)

### What is tool - Normal python functions:

@mcp.tool
def add(a:int,b:int) -> int:
    """This would take two numbers and return the addition of those two numbers"""
    return a + b

```

## Connect with the FastMCP Client

```python
from fastmcp import Client

async with Client(mcp) as client:
    print("Protocol Version",client.protocol_version)
    tools = await client.list_tools()
    print("Tools available in the server",tools)

```
