from fastmcp import FastMCP

def register(mcp: FastMCP) -> None:
    @mcp.tool
    def add(a: int, b: int) -> int:
        """2つの整数を足し合わせるツール"""
        return a + b