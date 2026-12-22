"""
Demo：用 FastMCP 创建 MCP 服务器（工具 + 资源 + 提示词）

【功能】
  演示用 fastmcp 库搭建一个 MCP 服务器，包含 MCP 三大核心能力：
  tool（工具 add）、resource（资源 greeting）、prompt（提示词模板 greet_user），
  通过 stdio 传输与客户端通信。

【知识点】
  1. MCP（Model Context Protocol）：大模型与外部工具/数据源通信的开放协议
  2. FastMCP("demo")：创建一个名为 demo 的 MCP 服务器实例
  3. @mcp.tool()：注册工具，供客户端/模型调用（如加法）
  4. @mcp.resource("greeting://default")：注册资源，用 URI 标识，提供静态数据
  5. @mcp.prompt()：注册提示词模板，可带参数与默认值（name、style）
  6. mcp.run(transport="stdio")：以标准输入输出作为传输方式启动服务
  7. 函数文档字符串作为工具描述

【应用】
  MCP 让大模型以统一方式接入各种工具和数据，正成为 AI 生态标准；
  本例是编写 MCP 服务端的入门模板，客户端见 McpClientWithFastMcp.py。

【运行前提】
  需安装 fastmcp（requirements.txt 中已列）；通常作为子进程被客户端启动，无需手动运行。
"""

from fastmcp import FastMCP

mcp = FastMCP("demo")

@mcp.tool()
def add(a, b):
    """两个数相加"""
    return a + b

# 为MCP实例添加资源
@mcp.resource("greeting://default")
def get_greeting():
    return "hello from static resource!"

# 为MCP实例添加提示词
@mcp.prompt()
def greet_user(name: str, style: str = "friendly"):
    styles = {
        "friendly": "写一句友善的问候",
        "formal": "写一句正式的问候",
        "casual": "写一句轻松的问候",
    }
    return f"为{name}{styles[style]}"


if __name__ == "__main__":
    mcp.run(transport="stdio")