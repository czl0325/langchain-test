"""
Demo：Reducer —— operator.mul 数值累乘

【功能】
  演示用 Annotated[float, operator.mul] 让数值字段累乘：
  初始 data=2.0，节点返回 5.0，最终 data = 2.0 * 5.0 = 10.0。

【知识点】
  1. operator.mul 作为 reducer：把新值与旧值相乘作为更新规则
  2. Annotated[float, operator.mul]：把乘法绑定到状态字段
  3. reducer 的通用性：任何二元函数都可作 reducer（add、mul、自定义函数）
  4. 对比 operator.add：add 是累加，mul 是累乘，体现 reducer 决定“如何合并更新”
  5. 状态更新公式：new_value = reducer(old_value, update_value)

【应用】
  理解 reducer 是“状态合并策略”后，可灵活用于计数、累乘、去重等聚合场景；
  为后面自定义 reducer 打基础。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict, Annotated
import operator
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages


class MultiplyState(TypedDict):
    data: Annotated[float, operator.mul]


def multiplier(state: MultiplyState):
    return {"data": 5.0}

builder = StateGraph(MultiplyState)
builder.add_node("multiplier", multiplier)
builder.add_edge(START, "multiplier")
builder.add_edge("multiplier", END)
app = builder.compile()
result = app.invoke({"data": 2.0})
print(result)
