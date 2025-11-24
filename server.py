from fastmcp import FastMCP

from tools import calculationTool, timeTool

# MCPサーバの準備
mcp = FastMCP(name="SampleServer")
# ツールの登録
calculationTool.register(mcp)
timeTool.register(mcp)

if __name__ == "__main__":
    """メイン"""
    mcp.run(transport="streamable-http") 