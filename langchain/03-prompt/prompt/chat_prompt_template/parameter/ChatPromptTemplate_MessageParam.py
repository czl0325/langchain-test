"""
Demo：ChatPromptTemplate 的 Message 对象参数写法

【功能】
  演示直接用消息对象（SystemMessage、HumanMessage、AIMessage）定义聊天模板，
  是 from_messages 支持的三种写法中最灵活、类型最明确的一种。

【知识点】
  1. SystemMessage / HumanMessage / AIMessage：LangChain 的消息类，分别表示系统/用户/助手消息
  2. 用消息对象构造模板：SystemMessage(content="...{name}...")，content 中仍可用占位符
  3. 与元组/字典写法对比：Message 对象写法更面向对象，便于程序化生成和类型检查
  4. format_messages：同样返回渲染后的消息对象列表

【应用】
  当消息需动态构造、复用已有消息对象或做复杂类型处理时，用 Message 对象写法更合适；
  能与消息处理逻辑（如历史消息）无缝衔接。

【运行前提】
  纯模板操作，无需连接模型即可运行。
"""

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

chat_prompt = ChatPromptTemplate.from_messages([
    SystemMessage(content="你是一个AI开发工程师，你的名字是{name}。"),
    HumanMessage(content="你能帮我做什么?"),
    AIMessage(content="我能开发很多{thing}。"),
    HumanMessage(content="{user_input}"),
])

prompt = chat_prompt.format_messages(name="小谷AI", thing="AI", user_input="7+3=?")
print(prompt)