"""
Demo：ChatPromptTemplate 的 MessagesPlaceholder（消息占位符）

【功能】
  演示用 MessagesPlaceholder 在聊天模板中插入一段动态消息列表，
  常用于注入聊天历史（memory），实现带上下文的多轮对话。

【知识点】
  1. MessagesPlaceholder("memory")：声明一个名为 memory 的占位符，运行时填入消息列表
  2. 占位符写法等价形式：("placeholder", "memory")
  3. invoke 时传入 memory：[HumanMessage, AIMessage] 作为历史对话注入
  4. 消息顺序：system 设定角色 → memory 历史消息 → human 当前问题，形成完整上下文
  5. to_string()：查看最终渲染出的完整提示词文本

【应用】
  这是实现“记忆/多轮对话”的关键技巧：把历史消息整体塞进占位符，
  让模型理解上下文，是聊天机器人、对话式助手的核心结构。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage
from langchain_ollama import ChatOllama

prompt = ChatPromptTemplate.from_messages([
    SystemMessage(content="你是一名python开发工程师，请认真回答我有关python的问题"),
    MessagesPlaceholder("memory"),
    # 也可以写成这样
    # ("placeholder", "memory"),
    HumanMessage(content="{question}")
])

prompt_value = prompt.invoke({
    "memory": [
        HumanMessage(content="我的名字叫靓仔，是一名程序员"),
        AIMessage(content="好的，靓仔你好")
    ],
    "question": "请问我叫什么名字？"
})
print(prompt_value.to_string())
print()
model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
result = model.invoke(prompt_value)
print(result.content)