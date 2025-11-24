from datetime import datetime
from fastmcp import FastMCP

def register(mcp: FastMCP) -> None:
    @mcp.tool
    def current_time() -> str:
        """現在の時刻を取得するツール"""
        return datetime.now().isoformat()