from mcp.server.fastmcp import FastMCP

mcp=FastMCP("Math")

@mcp.tool()
def add(a:int,b:int)->int:
    """Adds two numbers  """
    return a+b

@mcp.tool()
def multiple(a:int,b:int)->int:
    """Multiply two numbers"""
    return a*b

# The transport="stdio" agr tells the server to:
#Use standard input/output and to rececive and reond to tool function calls!
if __name__ == "__main__":
    mcp.run(transport="stdio")

print("Math server is running...!")