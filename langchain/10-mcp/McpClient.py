"""
Demo：LangChain 接入 MCP 工具 + Agent 交互式对话

【功能】
  演示完整的 LangChain + MCP 集成：从 mcp.json 读取服务器配置，
  用 MultiServerMCPClient 加载 MCP 工具，交给 create_agent 创建智能体，
  启动交互式对话循环，让模型自主调用 MCP 工具（如抓取网页、查天气）回答用户问题。

【知识点】
  1. MultiServerMCPClient：LangChain 的 MCP 适配器，可同时连接多个 MCP 服务器并汇总工具
  2. load_server：读取 mcp.json 中的 mcpServer 配置（服务器地址、传输方式等）
  3. await mcp_client.get_tools()：异步获取所有 MCP 工具列表
  4. create_agent(model, tools, system_prompt)：用工具创建智能体，系统提示规定何时用哪个工具
  5. await agent.ainvoke({"messages": [...]})：异步调用智能体，处理多轮工具决策
  6. 交互式循环：input() 读取输入，quit 退出，try/except 处理异常与 KeyboardInterrupt
  7. 对比 stdio 客户端：本例由配置文件驱动、面向 Agent，更接近生产用法

【应用】
  这是 MCP 与 LangChain Agent 结合的完整范例：
  通过配置灵活接入外部工具，让智能体具备联网、查天气等真实能力。

【运行前提】
  需安装 langchain-mcp-adapters、langchain-ollama 等；需启动 Ollama 并拉取 qwen3:8b；
  需同目录准备 mcp.json（配置 mcpServer 及对应 MCP 服务）。
"""

import json
import asyncio
import os

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_ollama import ChatOllama
from langchain.agents import create_agent

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)


def load_server(file_path="mcp.json"):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(script_dir, file_path)
    with open(full_path, "r", encoding="utf-8") as file:
        data = json.load(file)
        return data.get("mcpServer", {})


async def run_chat_loop():
    serve_cfg = load_server()
    mcp_client = MultiServerMCPClient(serve_cfg)
    tools = await mcp_client.get_tools()
    print(f"已加载工具：{[t.name for t in tools]}")

    agent = create_agent(model, tools, system_prompt="你是一个有用的助手，需要通过提供的工具来完成用户需求。当用户提供URL或要求获取网页内容时，必须使用fetch工具获取信息。当用户询问天气时，使用get_weather工具。")

    print("\n=== MCP 客户端已启动 ===")
    print("输入问题开始对话，输入 'quit' 退出\n")

    while True:
        try:
            user_input = input("你: ").strip()
            if not user_input:
                continue
            if user_input.lower() == "quit":
                print("再见！")
                break
            response = await agent.ainvoke({"messages": [{"role": "user", "content": user_input}]})
            if "messages" in response:
                last_message = response["messages"][-1]
                if hasattr(last_message, "content"):
                    print(f"\n助手: {last_message.content}\n")
                else:
                    print(f"\n助手: {last_message}\n")
            else:
                print(f"\n助手: {response}\n")
        except KeyboardInterrupt:
            print("\n\n再见！")
            break
        except Exception as e:
            print(f"\n错误: {e}\n")


if __name__ == "__main__":
    asyncio.run(run_chat_loop())
