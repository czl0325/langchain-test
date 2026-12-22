"""
Demo：用 mcp 官方库创建天气 MCP 服务器（SSE 传输）

【功能】
  演示用 mcp 官方 SDK（mcp.server.fastmcp）搭建一个天气查询 MCP 服务器：
  注册 get_weather 工具调用 OpenWeatherMap API，并以 SSE（HTTP）方式在 9000 端口提供服务。

【知识点】
  1. mcp.server.fastmcp.FastMCP：官方 SDK 的 FastMCP 类（与 fastmcp 包用法相近）
  2. @mcp.tool()：注册天气查询工具，函数文档字符串作为描述
  3. 密钥管理：os.getenv("WEATHER_APIKEY") 从环境变量读，配合 load_dotenv
  4. httpx.get(..., timeout=60)：带超时的 HTTP 请求
  5. mcp.sse_app() + uvicorn.run：把 MCP 服务包装成 SSE 应用，用 ASGI 服务器暴露
  6. 对比：另一个 McpServerWithFastMcp.py 用 stdio 传输，本例用 SSE（网络）传输

【应用】
  SSE 传输适合远程/网络部署的 MCP 服务，可被多个客户端共享；
  学习两种传输方式（stdio 本地 / SSE 网络）的适用场景。

【运行前提】
  需安装 mcp、uvicorn、httpx、python-dotenv；需在 .env 配置 WEATHER_APIKEY；需手动启动本服务。
"""

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
import os
import httpx
import uvicorn

load_dotenv(encoding="utf-8")
mcp = FastMCP("weather")

@mcp.tool()
def get_weather(loc: str) -> dict:
    """获取指定城市的天气信息"""
    url = "https://api.openweathermap.org/data/2.5/weather"
    query = {
        "q": loc,
        "appid": os.getenv("WEATHER_APIKEY"),
        "units": "metric",
        "lang": "zh-cn",
    }
    response = httpx.get(url, params=query, timeout=60)
    print(f"返回数据：{response}")
    data = response.json()
    return data

if __name__ == "__main__":
    uvicorn.run(mcp.sse_app(), host="0.0.0.0", port=9000)
