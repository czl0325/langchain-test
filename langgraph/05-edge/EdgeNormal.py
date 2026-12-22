"""
Demo：普通边（add_edge）—— 固定顺序的线性图

【功能】
  演示最基础的普通边用法：三个节点 node_a → node_b → node_c 按固定顺序串行执行，
  每个节点对 value 做不同运算（+1、*2、-1），观察状态逐步变化。

【知识点】
  1. add_edge(source, target)：普通边，固定从 source 流到 target
  2. 线性图：START → node_a → node_b → node_c → END，无分支
  3. total=False 的 TypedDict：字段非必需，节点可只返回部分字段
  4. 每个节点返回 {"value": ..., "step": ...} 更新状态
  5. 打印 builder.edges / builder.nodes：查看图的边与节点定义

【应用】
  普通边是构建顺序工作流的基础，适合步骤固定的数据处理流水线；
  与条件边（动态路由）配合可构建复杂工作流。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict

from langgraph.graph import StateGraph, START, END


class MyState(TypedDict, total=False):
    value: int
    step: str

def node_a(state: MyState) -> MyState:
    print("执行节点A")
    return { "value": state["value"] + 1, "step": "节点A执行完毕" }

def node_b(state: MyState) -> MyState:
    print("执行节点B")
    return { "value": state["value"] * 2, "step": "节点B执行完毕" }

def node_c(state: MyState) -> MyState:
    print("执行节点C")
    return { "value": state["value"] - 1, "step": "节点C执行完毕" }

builder = StateGraph(MyState)
builder.add_node("node_a", node_a)
builder.add_node("node_b", node_b)
builder.add_node("node_c", node_c)
builder.add_edge(START, "node_a")
builder.add_edge("node_a", "node_b")
builder.add_edge("node_b", "node_c")
builder.add_edge("node_c", END)
app = builder.compile()
result = app.invoke({ "value": 1 })
print(result)
print(builder.edges)
print(builder.nodes)