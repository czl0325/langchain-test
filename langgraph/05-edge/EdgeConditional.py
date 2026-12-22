"""
Demo：条件边（add_conditional_edges）—— 按状态值路由

【功能】
  演示用条件边根据状态的奇偶性动态选择下一个节点：
  check_value 返回 "odd" 或 "even"，映射到 handle_odd / handle_even 节点。

【知识点】
  1. add_conditional_edges(source, condition, mapping)：条件路由的核心 API
  2. 条件函数 check_value：接收 state，返回映射表中的键（这里按 value 奇偶）
  3. 映射字典 {"odd": "handle_odd", "even": "handle_even"}：把条件结果映射到目标节点
  4. 条件边让图具备分支能力，区别于固定顺序的普通边
  5. 打印 builder.edges / builder.nodes：查看图结构的构建信息

【应用】
  条件边是构建“if-else 工作流”“意图路由”“Agent 决策”的基础，
  是 LangGraph 实现动态流程控制的关键机制。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from langgraph.graph import StateGraph, START, END
from typing import TypedDict


class MyState(TypedDict):
    value: int

def check_value(state: MyState) -> str:
    """根据值的奇偶性返回下一个节点名称"""
    return "odd" if state["value"] % 2 != 0 else "even"

def handle_odd(state: MyState) -> dict:
    print("执行奇数操作")
    return {"value": state["value"] - 1}

def handle_even(state: MyState) -> dict:
    print("执行偶数操作")
    return {"value": state["value"] // 2}


builder = StateGraph(MyState)
builder.add_node("handle_odd", handle_odd)
builder.add_node("handle_even", handle_even)
builder.add_conditional_edges(START, check_value, {
    "odd": "handle_odd",
    "even": "handle_even"
})
builder.add_edge("handle_odd", END)
builder.add_edge("handle_even", END)
app = builder.compile()
result = app.invoke({ "value": 10 })
print(result)
print(builder.edges)
print(builder.nodes)