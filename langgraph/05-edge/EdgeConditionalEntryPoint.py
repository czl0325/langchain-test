"""
Demo：从 START 出发的条件边 —— 交互式意图路由

【功能】
  演示在 START 处用条件边按用户输入分派到不同处理节点：
  输入含 hello/hi 走 greeting，含 bye/exit 走 farewell，其他走 question；
  用 while 循环持续交互，输入 quit 退出。

【知识点】
  1. add_conditional_edges(START, route_input, mapping)：从入口就按输入路由
  2. route_input：对用户文本做关键词判断，返回分支键
  3. 三个处理节点：各自返回不同的 response 和 node_visited（标记走了哪条分支）
  4. 交互式循环：input() 读取输入，quit 退出，体会图对不同输入的响应
  5. node_visited 字段：便于观察本次输入被路由到哪个节点

【应用】
  这是“意图识别 + 分流”的典型模式，是对话机器人、客服系统的常见架构；
  展示了条件边在入口处按用户输入动态选路的用法。

【运行前提】
  需安装 langgraph；无需连接模型；运行时按提示输入文本即可。
"""

from langgraph.graph import StateGraph, START, END
from typing import TypedDict


class MyState(TypedDict):
    user_input: str
    response: str
    node_visited: str


def route_input(state: MyState) -> str:
    text = state["user_input"].lower()
    if "hello" in text or "hi" in text:
        return "greeting"
    elif "bye" in text or "exit" in text:
        return "farewell"
    else:
        return "question"

def handle_greet(state: MyState) -> dict:
    return {"response": "你好，很高兴遇到你！", "node_visited": "greeting_node"}

def handle_farewell(state: MyState) -> dict:
    return {"response": "再见，祝你有美好的一天！", "node_visited": "farewell_node"}

def handle_question(state: MyState) -> dict:
    return {"response": "我听到你的问题，需要更多帮助吗？", "node_visited": "question_node"}

graph = StateGraph(MyState)
graph.add_node("handle_greet", handle_greet)
graph.add_node("handle_farewell", handle_farewell)
graph.add_node("handle_question", handle_question)
graph.add_conditional_edges(START, route_input, {
    "greeting": "handle_greet",
    "farewell": "handle_farewell",
    "question": "handle_question",
})
graph.add_edge("handle_greet", END)
graph.add_edge("handle_farewell", END)
graph.add_edge("handle_question", END)
app = graph.compile()
while True:
    input_value = input("Please enter your question: ")
    if input_value.lower() == "quit":
        break
    result = app.invoke({"user_input": input_value})
    print(result)

