"""
Demo：子图与父图的状态字段交互（共享/私有字段）

【功能】
  演示父子图使用不同状态定义时的字段交互：
  父图 ParentState 只有 parent_message，子图 ChildState 有 parent_message + child_message；
  子图既更新了共享字段 parent_message，也产生私有字段 child_message。

【知识点】
  1. ParentState / ChildState：父子图各自的状态类型
  2. 共享字段 parent_message：父子同名，子图更新会同步回父图
  3. 私有字段 child_message：仅子图内部使用，父图状态中不出现
  4. 把子图作为节点加入父图：add_node('subgraph', subgraph)
  5. 状态字段的交集传递：父图只把共有字段传给子图

【应用】
  理解子图状态如何与父图映射，是设计模块化 Agent 的关键：
  明确哪些数据要共享、哪些是子模块内部私有，避免状态污染。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class ParentState(TypedDict, total=False):
    parent_message: list


class ChildState(TypedDict, total=False):
    parent_message: list
    child_message: str

def sub_node(state: ChildState) -> dict:
    parent_msg = state.get('parent_message', [])
    parent_msg.append("message from sub node update")
    return {'parent_message': parent_msg, 'child_message': "subgraph private message"}

def parent_node(state: ParentState) -> dict:
    parent_msg = state.get('parent_message', [])
    parent_msg.append("message from parent node")
    return {'parent_message': parent_msg}

subgraph_builder = StateGraph(ChildState)
subgraph_builder.add_node('sub_node', sub_node)
subgraph_builder.add_edge(START, 'sub_node')
subgraph_builder.add_edge('sub_node', END)
subgraph = subgraph_builder.compile()

builder = StateGraph(ParentState)
builder.add_node('parent_node', parent_node)
builder.add_node('subgraph', subgraph)
builder.add_edge(START, 'parent_node')
builder.add_edge('parent_node', 'subgraph')
builder.add_edge('subgraph', END)
graph = builder.compile()
print(graph.invoke({'parent_message': []}))
