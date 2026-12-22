"""
Demo：让大模型自主调用天气工具并用自然语言转述结果

【功能】
  演示“模型绑定工具 → 模型决定调用 → 解析工具参数 → 执行工具 → 再交给模型润色输出”的完整链路：
  用户问“今天厦门天气如何”，模型自动判断需调用 get_weather 工具，拿到 JSON 天气数据后再转述成中文自然描述。

【知识点】
  1. model.bind_tools([get_weather])：把工具绑定给模型，模型可按需发起工具调用
  2. JsonOutputKeyToolsParser(key_name=..., first_tool_only=True)：从模型输出中解析出指定工具的参数
  3. 工具调用链：llm | parser | get_weather，模型输出 → 参数 → 执行工具
  4. 两段式链：先 weather_chain 获取天气 JSON，再 output_chain 把 JSON 转成自然语言
  5. RunnableLambda 做数据搬运：把上一步结果包装成 {"weather_json": x} 传给下游模板
  6. 对比 Agent：这是“手动编排”的工具调用，Agent 则是让模型自主多轮决策（见 11-agent）

【应用】
  展示工具调用（Tool Calling）的底层机制，是理解 Agent 工作原理的重要过渡；
  实际项目多直接用 Agent，但理解这条链有助于排查工具调用问题。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型；需 .env 中配置 WEATHER_APIKEY；
  需同目录存在 QueryWeatherTool.py（本文件从中导入 get_weather）。
"""

from langchain_core.output_parsers import JsonOutputKeyToolsParser, StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.runnables import RunnableLambda
from QueryWeatherTool import get_weather

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
llm = model.bind_tools([get_weather])
parser = JsonOutputKeyToolsParser(key_name=get_weather.name, first_tool_only=True)
weather_chain = llm | parser | get_weather
output_prompt = PromptTemplate.from_template(
    """你将收到一段 JS0N格式的天气数据{weather_json}，请用简洁自然的方式将其转述给用户。
    以下是天气JSON 数据:
    请将其转换为中文天气描述，例如:“北京现在天气:多云，气温28°C，体感能见度很好，大约10公里。建议穿短袖
    有点闷热(约32°C)，湿度75%，微风(东南风2米/秒)，
    短裤。适合做户外运动。""")
output_parser = StrOutputParser()
output_chain = output_prompt | llm | output_parser

full_chain = weather_chain | RunnableLambda(lambda x: { "weather_json": x }) | output_chain
result = full_chain.invoke("今天厦门天气如何")
print(result)
