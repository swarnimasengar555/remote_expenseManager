import json

from fastmcp import FastMCP
import random

mcp = FastMCP("simple_calculator")

@mcp.tool()
def add_2_nos(a: int, b: int) -> int:
    """Add two integers and return their sum.

    Use this tool when you need to add exactly two whole numbers.
    Decimal numbers are not supported.

    Args:
        a: The first integer to add. Can be positive, negative, or zero.
        b: The second integer to add. Can be positive, negative, or zero.

    Returns:
        The sum of a and b.

    Example:
        add_2_nos(a=5, b=-3) returns 2.
    """
    return a + b


@mcp.tool()
def generate_number() -> int:
    """Generate a random integer between 1 and 100, inclusive.

    Use this tool when you need a random whole number in this fixed range.
    It takes no arguments, and the range cannot be changed. Each call is
    independent, so the same number may be returned more than once.

    This tool is not suitable for passwords, tokens, or other
    security-sensitive purposes.

    Returns:
        A pseudo-random integer from 1 to 100, including both 1 and 100.

    Example:
        generate_number() might return 42.
    """
    return random.randint(1, 100)

@mcp.resource("info://server")
def get_info():
    '''get information about the server'''
    info ={
        "server_name":"simple_calculator",
        "version":"1.0.0",
        "tools":["add_2_nos","generate_number"],
        "description":"A simple calculator server that can add two numbers and generate a random number.",
        "author":"swarnima sengar"
    }
    return json.dumps(info,indent=4)

if __name__ == "__main__":
    mcp.run(transport="http", port=8000, host="0.0.0.0")
