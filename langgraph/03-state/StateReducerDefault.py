"""
Demo：状态的默认 Reducer（覆盖式更新）

【功能】
  演示不带 Reducer 时状态的默认更新行为：
  节点返回的字段直接覆盖旧值（node1 把 foo 改成 22，node2 把 bar 整个替换成新列表）。

【知识点】
  1. 默认 reducer：节点返回的键值对覆盖状态中同名字段的旧值
  2. foo: int、bar: list[str]：普通字段无归约器，赋值即覆盖
  3. 对比 Annotated Reducer：本例是“覆盖”，后续 demo 演示 operator.add 等“累加”
  4. 节点依次返回不同字段，观察状态如何被逐步更新

【应用】
  理解默认覆盖行为很重要：若希望消息/列表追加而非替换，
  必须用 Annotated + reducer（如 add_messages / operator.add），否则数据会被意外覆盖。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict

from langgraph.graph import StateGraph, START, END


class DefaultReducerState(TypedDict):
    foo: int
    bar: list[str]


def node_default1(state: DefaultReducerState):
    print(state["foo"])
    print(state["bar"])
    return {"foo": 22}

def node_default2(state: DefaultReducerState):
    print()
    print(state["foo"])
    print(state["bar"])
    return {"bar": [11, 22, 33]}

builder = StateGraph(DefaultReducerState)
builder.add_node("node_default1", node_default1)
builder.add_node("node_default2", node_default2)
builder.add_edge(START, "node_default1")
builder.add_edge("node_default1", "node_default2")
builder.add_edge("node_default2", END)
app = builder.compile()
result = app.invoke(input={"foo": 11, "bar": ["hi"]})
print()
print(result)
