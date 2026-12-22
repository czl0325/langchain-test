"""
Demo：Send API —— 映射式并行分派（map-reduce 模式）

【功能】
  演示用 Send 实现“一对多”并行分派：
  generate_subjects 生成三个主题，条件边用 Send 为每个主题各自启动一个 make_joke 节点，
  最后把三个笑话汇总到 jokes 列表。

【知识点】
  1. Send(node_name, payload)：向指定节点发送独立状态，触发该节点的一次执行
  2. map_subjects_to_jokes 返回 list[Send]：为每个主题生成一个 Send，实现并行
  3. add_conditional_edges(..., 返回 Send 列表)：LangGraph 支持条件边返回 Send 做动态分派
  4. NotRequired + Annotated[list, lambda x,y: x+y]：jokes 字段用自定义 reducer 累积各分支结果
  5. map-reduce 模式：先分散（map，每个主题独立处理）再聚合（reduce，汇总到 jokes）

【应用】
  Send 是实现并行批处理、动态分派的核心 API，
  适合“对列表中每个元素执行相同处理再汇总”的场景（批量生成、多文档处理）。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict, Annotated, NotRequired

from langgraph.graph import StateGraph, START, END
from langgraph.types import Send


class MyState(TypedDict):
    subjects: NotRequired[list[str]]
    jokes: NotRequired[Annotated[list[str], lambda x, y: x + y]]

def generate_subjects(state: MyState) -> MyState:
    return {"subjects": ["猫", "狗", "程序员"]}

def make_joke(state: dict) -> dict:
    subject = state.get("subject", "未知")
    print(f"接收到主题: {subject}")
    print(f"处理节点make_joke，{subject}")
    joke_map = {
        "猫": "这是一个猫的笑话",
        "狗": "这是一个狗的笑话",
        "程序员": "这是一个程序员的笑话",
        "未知": "这是一个未知的笑话",
    }
    joke = joke_map.get(subject)
    return {"jokes": [joke]}

def map_subjects_to_jokes(state: MyState) -> list[Send]:
    subjects = state.get("subjects", [])
    return [Send("make_joke", { "subject": subject }) for subject in subjects]

builder = StateGraph(MyState)
builder.add_node("generate_subjects", generate_subjects)
builder.add_node("make_joke", make_joke)
builder.add_edge(START, "generate_subjects")
builder.add_conditional_edges("generate_subjects", map_subjects_to_jokes)
builder.add_edge("make_joke", END)
app = builder.compile()
result = app.invoke({ "subjects": [], "jokes": [] })
print(result)
