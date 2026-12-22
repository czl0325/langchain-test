"""
Demo：智能体工具选择 —— 天气比较（约束参数用原文城市名）

【功能】
  演示创建一个天气助手 Agent：通过精心的 system_prompt 约束模型行为——
  调用 get_weather 时必须使用用户原文的城市名（不翻译、不替换），
  并对“London 和 Chicago 哪个更热”这类多城市问题分别查工具后比较。

【知识点】
  1. create_agent + 单工具：把 get_weather 工具交给智能体自主调用
  2. 工具描述的作用：在函数 docstring 中强调“使用用户原文城市名，不要翻译替换”
  3. system_prompt 工程：明确规则（原文城市名、多城市分别查询再比较），引导模型正确用工具
  4. 多轮工具调用：一个问题触发多次工具调用（查两个城市），再汇总比较
  5. agent.invoke({"input": ...})：调用智能体；result["messages"][-1].content 取最终答案
  6. 提示词约束的重要性：大模型的翻译/替换倾向会通过提示词显式约束来纠正

【应用】
  展示如何用提示词工程约束 Agent 的工具调用行为，
  解决实际应用中“模型擅自改写参数导致工具调用失败”的常见问题。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型；需安装 httpx、python-dotenv；需在 .env 配置 WEATHER_APIKEY。
"""

from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from mcp.server.fastmcp import FastMCP
import os
import httpx

load_dotenv(encoding="utf-8")

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
mcp = FastMCP("weather")


@mcp.tool()
def get_weather(loc: str) -> dict:
    """获取指定城市的天气信息，loc参数为城市名称，必须使用用户原文中的城市名（如London、Chicago），不要翻译或替换"""
    url = "https://api.openweathermap.org/data/2.5/weather"
    query = {"q": loc, "appid": os.getenv("WEATHER_APIKEY"), "units": "metric", "lang": "zh-cn", }
    response = httpx.get(url, params=query, timeout=60)
    data = response.json()
    return data


agent = create_agent(model, [get_weather], system_prompt="你是一个天气助手。重要规则：调用get_weather时，loc参数必须使用用户原文中提到的城市名称，保持原始语言，不要翻译、不要替换成其他城市。当用户询问多个城市天气时，分别调用工具获取数据并进行比较。")
result = agent.invoke({"input": "London和Chicago哪个城市更热？请查询这两个城市的天气并比较。"})
print(result["messages"][-1].content)
