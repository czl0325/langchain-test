"""
Demo：ChatPromptTemplate 的字典（Dict）参数写法

【功能】
  演示用字典 {"role": ..., "content": ...} 的形式定义聊天消息模板，
  对比元组写法，理解 from_messages 接受的不同入参格式。

【知识点】
  1. 字典写法：{"role": "system", "content": "..."}，键为 role 和 content
  2. 与元组写法的等价性：("human", "...") 等价于 {"role": "human", "content": "..."}
  3. content 中同样支持 {变量} 占位符
  4. 三种写法对比：元组（最简洁）、字典（结构清晰）、Message 对象（最灵活）

【应用】
  当消息来自配置、JSON 等结构化数据时，字典写法更容易直接映射，减少格式转换。

【运行前提】
  纯模板操作，无需连接模型即可运行。
"""

from langchain_core.prompts import ChatPromptTemplate

chat_prompt = ChatPromptTemplate.from_messages([
    {"role": "system", "content": "你是一个AI开发工程师，你的名字是{name}。"},
    {"role": "human", "content": "你能帮我做什么?"},
    {"role": "ai", "content": "我能开发很多{thing}。"},
    {"role": "human", "content": "{user_input}"}
])

prompt = chat_prompt.format_messages(name="小谷AI", thing="AI", user_input="7+3=?")
print(prompt)
