"""
Demo：LangGraph HelloWorld —— 最小状态图入门

【功能】
  演示 LangGraph 最基础的工作流：定义状态 → 两个节点（greeting、add_emoji）→
  用边连接 START→节点→节点→END → 编译 → 调用，最后打印 ASCII 图和 Mermaid 图。

【知识点】
  1. StateGraph(StateSchema)：以状态类型创建图构建器
  2. TypedDict 定义状态：声明图中流转的数据字段（name、greeting）
  3. 节点函数：接收 state、返回部分状态字典（只返回更新的字段）
  4. add_node / add_edge：注册节点与连接边
  5. START / END：图的虚拟起点和终点
  6. graph.compile()：编译为可执行的 CompiledStateGraph
  7. app.invoke(初始状态)：运行图，返回最终状态
  8. get_graph().print_ascii() / draw_mermaid()：可视化图结构

【应用】
  这是学习 LangGraph 的第一个示例，理解“状态 + 节点 + 边”三要素是掌握所有高级特性的基础。

【运行前提】
  需安装 langgraph；无需连接模型、无需外部服务。
"""

from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class HelloState(TypedDict):
    name: str
    greeting: str


def greeting(state: HelloState) -> dict:
    name = state["name"]
    return {"greeting": f"Hello, {name}!"}


def add_emoji(state: HelloState) -> dict:
    greet = state["greeting"]
    return {"greeting": f"{greet} 。。。😀"}


graph = StateGraph(HelloState)
graph.add_node("greeting", greeting)
graph.add_node("add_emoji", add_emoji)

graph.add_edge(START, "greeting")
graph.add_edge("greeting", "add_emoji")
graph.add_edge("add_emoji", END)

app = graph.compile()

result = app.invoke({"name": "z3"})
print(result)

app.get_graph().print_ascii()
print(app.get_graph().draw_mermaid())