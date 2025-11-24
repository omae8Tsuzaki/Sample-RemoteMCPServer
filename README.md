# Sample-RemoteMCPServer

リモートで通信を行うMCPサーバーの実装例

## 説明

- MCPサーバの実装方法を勉強するために作成したリポジトリ
- Streamable Http 方式の MCP サーバー
- ツールを新たに登録する場合は、`/tools` 直下に作成し、`server.py` で登録する

## 実行方法

1. `server.py` を起動
2. MCPホストの `mcp.json` などに以下のように指定

    ```json
    {
        "servers": {
            "SampleServer":{
            "url": "http://127.0.0.1:8000/mcp"
            }
        }
    }
    ```

## 参考

- [FastMCP で Streamable HTTP の MCPクライアント・サーバ の実装](https://note.com/npaka/n/n3e0c691fd328)
