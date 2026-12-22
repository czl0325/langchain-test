"""
Demo：Reducer —— operator.add 列表累加

【功能】
  演示用 Annotated[list[int], operator.add] 让列表字段累加：
  两个节点分别返回 [1,2] 和 [3,4]，最终 data 为 [0] + [1,2] + [3,4]，而非覆盖。

【知识点】
  1. operator.add 作为 reducer：对列表做拼接、对数字做求和
  2. Annotated[list[int], operator.add]：把 list 的 + 运算作为更新规则
  3. 多个节点更新同一字段：每次更新都叠加到当前值上
  4. 对比默认覆盖：无 reducer 时后一个节点会覆盖前一个的结果
  5. 与 add_messages 区别：add_messages 面向消息对象，operator.add 是通用拼接

【应用】
  需要把多个节点的产出累积到一个列表（如收集多步结果、多路检索）时，
  operator.add 是最简洁的 reducer 写法。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict, Annotated
import operator
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages


class ListAddState(TypedDict):
    data: Annotated[list[int], operator.add]


def producer1(state: ListAddState):
    return {"data": [1, 2]}

def producer2(state: ListAddState):
    return {"data": [3, 4]}

builder = StateGraph(ListAddState)
builder.add_node("producer1", producer1)
builder.add_node("producer2", producer2)
builder.add_edge(START, "producer1")
builder.add_edge("producer1", "producer2")
builder.add_edge("producer2", END)
app = builder.compile()
result = app.invoke({"data": [0]})
print(result)
