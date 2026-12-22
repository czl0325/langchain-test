"""
Demo：图流式输出 —— updates 与 values 两种模式

【功能】
  演示用 app.stream 流式获取图执行过程：
  分别用 stream_mode="updates"（每步的增量更新）和 "values"（每步的完整状态）打印，对比差异。

【知识点】
  1. app.stream(input, stream_mode=...)：流式返回图执行的中间结果
  2. stream_mode="updates"：产出每个节点执行后的增量更新字典（只含被更新字段）
  3. stream_mode="values"：产出每个节点执行后的完整状态快照
  4. for chunk in app.stream(...)：逐个消费流式数据块
  5. 对比 invoke：invoke 只返回最终结果，stream 能看到执行过程

【应用】
  流式输出用于向用户展示进度、实时反馈（如 Agent 的思考步骤），
  是构建响应式 AI 应用体验的基础；理解 updates/values 差异有助于选对模式。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.graph.state import CompiledStateGraph


class MyState(TypedDict, total=False):
    topic: str
    joke: str


def define_topic(state: MyState) -> dict:
    return {'topic': state["topic"] }

def generate_joke(state: MyState) -> dict:
    return {'joke': "this is a joke about " + state["topic"] }

app: CompiledStateGraph = (
    StateGraph(MyState)
    .add_node("define_topic", define_topic)
    .add_node("generate_joke", generate_joke)
    .add_edge(START, "define_topic")
    .add_edge("define_topic", "generate_joke")
    .add_edge("generate_joke", END)
    .compile()
)
for chunk in app.stream({"topic": "cat"}, stream_mode="updates"):
    print(chunk)
print()
for chunk in app.stream({"topic": "cat"}, stream_mode="values"):
    print(chunk)

