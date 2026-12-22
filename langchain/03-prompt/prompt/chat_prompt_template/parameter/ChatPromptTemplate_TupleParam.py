"""
Demo：ChatPromptTemplate 的元组（Tuple）参数写法

【功能】
  演示用二元组 (role, content) 的形式定义聊天消息模板，
  是 from_messages 支持的多种消息入参写法之一。

【知识点】
  1. 元组写法：(role, content)，如 ("system", "...")、("human", "...")
  2. role 取值：system（系统）、human（用户）、ai（助手）
  3. content 中可用 {变量} 占位符，由 format_messages 填充
  4. 与其他写法对比：本系列还有 Dict 参数、Message 对象参数两种写法

【应用】
  元组写法最简洁，是定义聊天模板时最常用、推荐优先掌握的形式。

【运行前提】
  纯模板操作，无需连接模型即可运行。
"""

from langchain_core.prompts import ChatPromptTemplate

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个AI开发工程师，你的名字是{name}。"),
    ("human", "你能帮我做什么?"),
    ("ai", "我能开发很多{thing}。"),
    ("human", "{user_input}"),
])

prompt = chat_prompt.format_messages(name="小谷AI", thing="AI", user_input="7+3=?")
print(prompt)

