"""
Demo：StrOutputParser 基础用法（解析模型输出为纯文本）

【功能】
  演示用 StrOutputParser 把模型返回的 AIMessage 提取为纯字符串，
  对比 JsonOutputParser，理解最常用、最简单的输出解析器。

【知识点】
  1. StrOutputParser：把 AIMessage 的 content 提取为纯字符串（str）
  2. parser.invoke(result1)：对模型响应执行解析，得到干净的文本
  3. 对比：result1.content 是模型原始内容，result2 是解析后的字符串
  4. 在 LCEL 链中的角色：model | StrOutputParser 是链末尾最常见的收尾组件

【应用】
  绝大多数只需要文本答案的场景（问答、摘要、翻译）都用 StrOutputParser 收尾；
  它是 LCEL 链中出场率最高的输出解析器。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

from langchain_core.output_parsers import StrOutputParser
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

parser = StrOutputParser()
result2 = parser.invoke(result1)
print(result2)


