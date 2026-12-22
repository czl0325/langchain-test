"""
Demo：JsonOutputParser 结合 Pydantic 生成格式指令（get_format_instructions）

【功能】
  演示用 Pydantic 模型 Person 定义期望的 JSON 结构，
  通过 JsonOutputParser.get_format_instructions() 自动生成“格式说明”，
  并注入提示词，引导模型严格按该结构输出。

【知识点】
  1. Pydantic BaseModel + Field(description=...)：用类型注解定义数据结构及字段含义
  2. JsonOutputParser(pydantic_object=Person)：绑定数据模型的解析器
  3. get_format_instructions()：自动生成 JSON Schema 格式说明文本，插入提示词告知模型
  4. 格式化指令注入：把 {format_instructions} 作为模板变量，让模型知道输出结构
  5. 结构化输出闭环：定义结构 → 生成指令 → 引导模型 → （后续可）解析校验

【应用】
  这是让模型稳定输出指定 JSON 结构的标准做法：
  光靠提示词描述格式不可靠，用 Pydantic + 格式指令能大幅提升结构一致性。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型；需安装 pydantic。
"""

from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field


class Person(BaseModel):
    time: str = Field(description="时间")
    person: str = Field(description="人物")
    event: str = Field(description="事件")

parser = JsonOutputParser(pydantic_object=Person)
format_instructions = parser.get_format_instructions()

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个AI助手，你只能输出结构化json数据。"),
    ("human", "请生成一个{topic}的新闻，{format_instructions}")
])
prompt = chat_prompt.format_messages(topic="小米su7跑车", format_instructions=format_instructions)
print(prompt)
model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
result = model.invoke(prompt)
print(result.content)
