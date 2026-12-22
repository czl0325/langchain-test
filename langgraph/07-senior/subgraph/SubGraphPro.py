"""
Demo：父图显式调用子图（节点内 invoke 子图）

【功能】
  演示另一种子图复用方式：不在 add_node 中直接嵌入子图，
  而是在父图节点 parent_node 内部手动构造子图输入、调用 subgraph.invoke()、取回结果。

【知识点】
  1. 手动调用子图：parent_node 内 subgraph.invoke(subgraph_input) 得到结果
  2. 字段映射：父图的 user_query 映射为子图的 analysis_input
  3. 结果提取：从子图响应中取 analysis_result 写入父图 final_answer
  4. 对比 SubGraphHello/Simple：那两例把子图当节点；本例在节点内显式调用
  5. 两种方式取舍：嵌入更自动、显式调用更可控（可做字段转换、前后处理）

【应用】
  当父子状态结构差异大、需要在调用子图前后做数据转换时，
  显式 invoke 子图更灵活，是组合复杂 Agent 的实用技巧。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict

from langgraph.graph import StateGraph, START, END


class ParentState(TypedDict, total=False):
    user_query: str
    final_answer: str


class ChildState(TypedDict, total=False):
    analysis_input: str
    analysis_result: str
    intermediate_step: list

def subgraph_analysis(state: ChildState) -> ChildState:
    query = state['analysis_input']
    state["intermediate_step"] = [f"解析查询:{query}", "执行分析逻辑", "生成结果"]
    state["analysis_result"] = f"针对问题：{query}，这是子图的处理结果"
    return state

subgraph_builder = StateGraph(ChildState)
subgraph_builder.add_node("subgraph_analysis", subgraph_analysis)
subgraph_builder.add_edge(START, 'subgraph_analysis')
subgraph_builder.add_edge('subgraph_analysis', END)
subgraph = subgraph_builder.compile()

def parent_node(state: ParentState) -> ParentState:
    subgraph_input = {
        "analysis_input": state['user_query'],
        "analysis_result": "",
        "intermediate_step": [],
    }
    subgraph_response = subgraph.invoke(subgraph_input)
    return {
        "final_answer": subgraph_response['analysis_result'],
    }

builder = StateGraph(ParentState)
builder.add_node("parent_node", parent_node)
builder.add_edge(START, "parent_node")
builder.add_edge("parent_node", END)
graph = builder.compile()
print(graph.invoke({"user_query": "父节点提问"}))
