"""
Demo：图的输入/输出 Schema（input_schema / output_schema）

【功能】
  演示为图分别定义输入状态（InputState）和输出状态（OutputState），
  整体状态 OverallState 继承两者；编译后图只接收输入字段、只返回输出字段。

【知识点】
  1. InputState / OutputState：把状态拆成“对外输入”和“对外输出”两部分
  2. OverallState(InputState, OutputState)：整体状态继承两者，供节点内部使用
  3. StateGraph(OverallState, input_schema=..., output_schema=...)：分别声明内外 schema
  4. 数据隐藏：answer_node 返回 question 和 answer，但输出只暴露 answer
  5. 状态继承：TypedDict 支持多继承合并字段

【应用】
  大型图中节点间需要共享很多中间状态，但不希望全部暴露给调用方，
  用 input/output schema 可定义清晰的图接口，封装内部细节。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict
from langgraph.graph import START, END, StateGraph

class InputState(TypedDict):
    question: str

class OutputState(TypedDict):
    answer: str

class OverallState(InputState, OutputState):
    pass

def answer_node(state: InputState) -> dict:
    print(f"执行answer节点，输入{state}")
    answer = "再见" if "bye" in state["question"].lower() else "你好"
    return {"answer": answer, "question": state["question"]}


builder = StateGraph(OverallState, input_schema=InputState, output_schema=OutputState)
builder.add_node("answer_node", answer_node)
builder.add_edge(START, "answer_node")
builder.add_edge("answer_node", END)
graph = builder.compile()
result = graph.invoke({"question": "你好"})
print(result)
result = graph.invoke({"question": "bye"})
print(result)