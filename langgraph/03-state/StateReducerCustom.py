"""
Demo：自定义 Reducer 函数

【功能】
  演示编写自己的 reducer 函数 my_operate_multiply(current, update)，
  用 Annotated[float, my_operate_multiply] 绑定，实现带特殊逻辑（current==0 时特殊处理）的状态合并。

【知识点】
  1. 自定义 reducer 签名：(current, update) -> new_value，接收旧值和新值返回合并结果
  2. Annotated[float, my_operate_multiply]：把自定义函数作为状态字段的更新规则
  3. 特殊逻辑：current==0 时 return update * 1.0，避免初始为 0 时乘积累积失效
  4. 对比内置 operator.mul：自定义可实现初始化、去重、限长等任意规则
  5. reducer 是纯函数：不应有副作用，只负责合并两个值

【应用】
  当内置 reducer 无法满足需求（如需初始化语义、按 ID 去重消息、限制列表长度）时，
  自定义 reducer 提供完全的灵活性。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END


def my_operate_multiply(current: float, update: float) -> float:
    if current == 0:
        return update * 1.0
    return current * update


class MultiplyState(TypedDict):
    factor: Annotated[float, my_operate_multiply]


def multiplier(state: MultiplyState):
    return {"factor": 5.0}


builder = StateGraph(MultiplyState)
builder.add_node("multiplier", multiplier)
builder.add_edge(START, "multiplier")
builder.add_edge("multiplier", END)
app = builder.compile()
result = app.invoke({"factor": 2.0})
print(result)
