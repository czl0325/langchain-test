"""
Demo：用构造方法创建 ChatPromptTemplate（聊天提示词模板）

【功能】
  演示通过构造函数传入消息元组列表来创建聊天模板：依次包含 system、human、ai、human 四种角色消息，
  格式化后交给模型对话，体会多角色消息的对话结构。

【知识点】
  1. ChatPromptTemplate([...])：用消息列表构造聊天模板，区别于单字符串的 PromptTemplate
  2. 消息元组 (role, content)：第一个元素是角色（system/human/ai），第二个是内容模板
  3. 多角色对话结构：system 设定身份、human 提问、ai 历史回答、human 再次提问
  4. format_messages(...)**：填入变量，返回消息对象列表
  5. 与 PromptTemplate 的区别：聊天模板保留角色信息，适合聊天模型

【应用】
  真实对话往往是多轮、带角色的，ChatPromptTemplate 能精确表达这种结构，
  是构建聊天机器人、智能助手的标准提示词工具。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

chat_template = ChatPromptTemplate([
    ("system", "你是一个AI开发工程师，你的名字是{name}。"),
    ("human", "你能帮我做什么?"),
    ("ai", "我能开发很多{thing}。"),
    ("human", "{user_input}"),
])
prompt = chat_template.format_messages(name="小谷AI", thing="AI", user_input="7+3=?")
print(prompt)

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
result = model.invoke(prompt)
print(result)
print(result.content)

