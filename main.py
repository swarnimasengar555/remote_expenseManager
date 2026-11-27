from fastmcp import FastMCP
import random

mcp = FastMCP("demo")

@mcp.tool()
def add_2_nos(a: int, b:int)->int:
    '''function to add two numbers'''
    return a + b

@mcp.tool()
def generate_number()->int:
    '''function that generates a random number'''
    return random.randint(1,100)

if __name__ == "__main__":
    mcp.run()
