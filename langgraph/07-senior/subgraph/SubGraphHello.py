"""
Demo：子图入门 —— 把一个图作为节点嵌入父图

【功能】
  演示最简子图：先构建一个单节点子图 subgraph，
  再把它作为节点加入父图 parent（add_node("subgraph", subgraph)），运行父图观察结果。

【知识点】
  1. 子图也是编译后的图：subgraph = subgraph_builder.compile()
  2. add_node("subgraph", subgraph)：把编译好的图当作一个节点复用
  3. 共享状态：父子图用相同的 MyState（messages: Annotated[list, operator.add]）
  4. 状态传递：父图状态传给子图，子图更新后再返回父图
  5. 模块化：子图封装可复用逻辑，父图负责编排

【应用】
  子图是构建大型、模块化 Agent 系统的关键：把复杂系统拆成多个可复用子图，
  便于分工开发、测试和维护（如多 Agent 系统中每个 Agent 是一个子图）。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

import operator
from typing import TypedDict, Annotated

from langgraph.graph import StateGraph, START, END


class MyState(TypedDict):
    messages: Annotated[list, operator.add]

def sub_node(state: MyState) -> dict:
    return {'messages': ["response from subgraph"]}


subgraph_builder = StateGraph(MyState)
subgraph_builder.add_node("sub_node", sub_node)
subgraph_builder.add_edge(START, "sub_node")
subgraph_builder.add_edge("sub_node", END)
subgraph = subgraph_builder.compile()

builder = StateGraph(MyState)
builder.add_node("subgraph", subgraph)
builder.add_edge(START, "subgraph")
builder.add_edge("subgraph", END)
graph = builder.compile()

print(graph.invoke({"messages": ["main graph"]}))
