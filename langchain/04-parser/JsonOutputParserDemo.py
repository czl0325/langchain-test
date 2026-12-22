"""
Demo：JsonOutputParser 基础用法（解析模型输出为 JSON）

【功能】
  演示让模型以 JSON 格式回答问题（要求含 q、a 字段），
  再用 JsonOutputParser 把模型返回的 JSON 字符串解析成 Python 字典。

【知识点】
  1. 结构化输出：通过提示词要求模型返回 JSON，是让大模型输出可被程序处理数据的关键
  2. JsonOutputParser：把模型文本输出中的 JSON 解析为 dict/list 的解析器
  3. parser.invoke(result1)：对 AIMessage 调用解析器，得到结构化数据
  4. 对比：先打印原始 result1.content（字符串），再打印解析后的 result2（字典），观察差异

【应用】
  当后续程序需要基于模型结果做逻辑判断、存数据库、渲染 UI 时，
  必须把自由文本转成结构化数据，JsonOutputParser 是最常用的方案之一。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama


chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个{role}，请简短回答我提出的问题，结果返回json形式，q字段表示问题，a字段表示答案。"),
    ("human", "请回答：{question}")
])

prompt = chat_prompt.invoke({"role":"AI助手","question":"什么是langchain，100字以内简短回答"})
print(prompt)
model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
result1 = model.invoke(prompt)
print(result1.content)

parser = JsonOutputParser()
result2 = parser.invoke(result1)
print(result2)