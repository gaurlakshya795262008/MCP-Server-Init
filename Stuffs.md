# Creating the first MCP Server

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

## Basic Level: Type Hints se Auto Schema

```python
from fastmcp import FastMCP

mcp = FastMCP(name="Basic Server")

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b
```

## Intermediate Level: Field, Literal, aur Defaults

```python
from typing import Literal
from fastmcp import FastMCP
from pydantic import BaseModel, Field

mcp = FastMCP(name="Mid Server")

class SearchQuery(BaseModel):
    query: str = Field(..., min_length=2, description="Search keyword for docs")
    mode: Literal["fast", "accurate"] = Field(default="fast", description="Search speed vs depth")
    limit: int = Field(default=5, ge=1, le=20, description="Max results to return")

@mcp.tool
def search_docs(params: SearchQuery) -> dict:
    """Search documentation with strict options."""
    return {"query": params.query, "mode": params.mode, "limit": params.limit}
```

## Production Level: Nested Models, Validators, aur Clean Outputs

```python
from typing import Literal
from fastmcp import FastMCP
from pydantic import BaseModel, ConfigDict, Field, field_validator

mcp = FastMCP(name="Prod Server")

class Address(BaseModel):
    model_config = ConfigDict(extra="forbid")
    city: str = Field(..., min_length=2, description="Destination city")
    pincode: str = Field(..., pattern=r"^\d{6}$", description="6-digit postal code")

class ShipmentRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    order_id: str = Field(..., min_length=4, description="Unique order identifier")
    priority: Literal["standard", "express"] = Field(default="standard")
    destination: Address

    @field_validator("order_id")
    @classmethod
    def normalize_order_id(cls, v: str) -> str:
        return v.strip().upper()

class ShipmentResponse(BaseModel):
    status: Literal["booked"]
    order_id: str
    city: str

@mcp.tool
def book_shipment(payload: ShipmentRequest) -> ShipmentResponse:
    """Book a shipment after validating order and destination schema."""
    return ShipmentResponse(
        status="booked",
        order_id=payload.order_id,
        city=payload.destination.city,
    )
```

```bash
my_mcp_server/
├── .env.example
├── .gitignore
├── pyproject.toml        # ya requirements.txt
├── Dockerfile
└── src/
    └── my_server/
        ├── __init__.py
        ├── config.py     # env vars & settings
        ├── schemas.py    # Pydantic models
        ├── services.py   # external APIs / DB / core logic
        └── server.py     # FastMCP setup & entry point
```
