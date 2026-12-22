"""
Demo：with_structured_output + TypedDict 实现结构化输出

【功能】
  演示用 with_structured_output(AnimalList) 让模型直接按预定义结构输出：
  用 TypedDict + Annotated 描述“动物 + emoji”的数据结构，模型返回符合该结构的字典。

【知识点】
  1. model.with_structured_output(Schema)：返回一个新模型，调用后直接得到结构化对象而非 AIMessage
  2. TypedDict + Annotated[str, "说明"]：定义输出结构，Annotated 中的字符串作为字段描述
  3. 嵌套结构：AnimalList 中包含 list[Animal]，演示复杂嵌套 Schema
  4. 底层机制：模型输出 JSON → 自动解析为指定结构，省去手动 JsonOutputParser
  5. 对比 JsonOutputParser：with_structured_output 更简洁，结构化能力由模型端保障

【应用】
  需要模型输出稳定结构（列表、嵌套对象）时，with_structured_output 是首选方案；
  用 TypedDict 定义轻量结构，无需 Pydantic 类即可用。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型（模型需支持结构化/JSON 输出）。
"""

from typing import TypedDict, Annotated
from langchain_ollama import ChatOllama
"""
格式化输出模型的结果
"""
class Animal(TypedDict):
    animal: Annotated[str, "动物"]
    emoji: Annotated[str, "表情"]

class AnimalList(TypedDict):
    animals: Annotated[list[Animal], "动物与表情列表"]

messages = [{"role": "user", "content":"任意生成三种动物，以及他们的emoji表情"}]
model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
output = model.with_structured_output(AnimalList)
result = output.invoke(messages)
print(result)