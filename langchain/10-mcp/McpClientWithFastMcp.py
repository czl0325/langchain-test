"""
Demo：用 FastMCP 客户端调用本地 MCP 服务器（stdio 传输）

【功能】
  演示用 fastmcp 的 Client 连接同目录的 McpServerWithFastMcp.py 服务，
  调用其中的 add 工具计算 5+3，并打印结果。

【知识点】
  1. Client(transport=...)：创建 MCP 客户端，需指定传输方式
  2. PythonStdioTransport(server_path)：以子进程方式启动服务器脚本，通过 stdin/stdout 通信
  3. os.path.dirname(os.path.abspath(__file__))：基于脚本位置拼绝对路径，避免工作目录问题
  4. async with Client(...)：异步上下文管理器，自动建立/关闭连接
  5. await client.call_tool("add", {"a": 5, "b": 3})：按工具名与参数字典调用工具
  6. result.content[0].text：读取工具返回的文本内容

【应用】
  展示 MCP 客户端如何发现并调用服务端工具，是“服务端+客户端”配对的入门示例；
  理解 stdio 传输有助于掌握本地 MCP 集成方式。

【运行前提】
  需安装 fastmcp；需同目录存在 McpServerWithFastMcp.py；无需连接大模型。
"""

import asyncio
import os
from fastmcp import Client
from fastmcp.client.transports import PythonStdioTransport

async def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    server_path = os.path.join(script_dir, "McpServerWithFastMcp.py")
    async with Client(transport=PythonStdioTransport(server_path)) as client:
        result = await client.call_tool("add", {"a": 5, "b": 3})
        print(result.content[0].text)  # 输出: 8

if __name__ == "__main__":
    asyncio.run(main())