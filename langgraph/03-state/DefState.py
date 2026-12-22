"""
Demo：定义图状态（State）与 START→END 直通边

【功能】
  演示用 TypedDict 定义状态结构，并构建一个只有 START→END 直通边的最小图：
  输入状态经过图原样返回，帮助理解“状态是什么、图如何透传状态”。

【知识点】
  1. TypedDict 定义状态：字段 user_input、response、count、process_data 及其类型
  2. StateGraph(BasicState)：用状态类型创建图
  3. add_edge(START, END)：起点直接连终点，无节点的空图
  4. app.invoke(input_state)：传入状态字典，图返回处理后状态
  5. 状态是图的核心：所有节点读写同一份状态，字段类型定义即数据契约

【应用】
  理解“状态驱动”是 LangGraph 与链式编排的本质区别；
  即使没有节点，状态也能透传，是学习状态定义的最小示例。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict
from langgraph.graph import START, END, StateGraph

class BasicState(TypedDict):
    user_input: str
    response: str
    count: str
    process_data: str

basic_state = StateGraph(BasicState)
basic_state.add_edge(START, END)
app = basic_state.compile()
input_state = {
    "user_input": "hello",
    "response": "world",
    "count": "3",
    "process_data": {"k1": "v1", "k2": "v2"},
}
result = app.invoke(input_state)
print(result)
