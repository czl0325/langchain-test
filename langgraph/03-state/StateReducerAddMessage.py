"""
Demo：Reducer —— add_messages 消息追加器

【功能】
  演示用 Annotated[list, add_messages] 定义消息字段：
  两个节点各自返回一条 assistant 消息，最终状态中会累积两条消息（而非互相覆盖）。

【知识点】
  1. add_messages：LangGraph 内置 reducer，把新消息追加到旧消息列表（而非替换）
  2. Annotated[list, add_messages]：把 reducer 绑定到状态字段的写法
  3. 消息可用元组 ("assistant", "...") 表示，add_messages 会转成消息对象
  4. 对比默认 reducer：默认是覆盖，加 add_messages 后是追加
  5. 两个节点都从 START 分叉，各自向 messages 追加内容

【应用】
  add_messages 是构建对话状态的标准 reducer，几乎所有聊天 Agent 都用它，
  确保多轮对话消息不断累积、不丢失。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict, Annotated

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages


class AddMessageState(TypedDict):
    messages: Annotated[list, add_messages]


def chat_node1(state: AddMessageState):
    return {"messages": [("assistant", "hello from node1")]}

def chat_node2(state: AddMessageState):
    return {"messages": [("assistant", "hello from node2")]}

builder = StateGraph(AddMessageState)
builder.add_node("chat_node1", chat_node1)
builder.add_node("chat_node2", chat_node2)
builder.add_edge(START, "chat_node1")
builder.add_edge(START, "chat_node2")
builder.add_edge("chat_node1", END)
builder.add_edge("chat_node2", END)
app = builder.compile()
result = app.invoke({"messages": [("user", "Hi")]})
print(result)
