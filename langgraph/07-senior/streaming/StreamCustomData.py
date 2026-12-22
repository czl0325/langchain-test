"""
Demo：自定义流式数据（get_stream_writer + stream_mode="custom"）

【功能】
  演示在节点内部用 get_stream_writer() 主动推送自定义数据（如进度、状态），
  调用端用 stream_mode="custom" 接收这些自定义消息，实现细粒度的过程反馈。

【知识点】
  1. get_stream_writer()：在节点内获取流式写入器
  2. writer({"custom_key": "..."})：推送任意自定义字典数据
  3. stream_mode="custom"：只接收节点用 writer 推送的自定义数据
  4. 自定义流 vs 状态流：自定义数据不写入状态，仅用于过程通知（如进度条）
  5. 可推送多个阶段（步骤1/2/3、status=running/completed），实时反馈执行进度

【应用】
  适合向前端推送“正在检索…”“生成中…”等进度提示，或输出不适合放进状态的调试信息；
  是构建良好交互体验的高级流式技巧。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict

from langgraph.config import get_stream_writer
from langgraph.graph.state import CompiledStateGraph, StateGraph
from langgraph.constants import START, END


class MyState(TypedDict, total=False):
    question: str
    answer: str
    progress: list


def node_with_custom_key(state: MyState) -> MyState:
    writer = get_stream_writer()
    writer({"custom_key": "开始处理查询"})
    writer({"progress": "步骤1：分析内容", "status": "running"})
    question = state['question']
    writer({"progress": "步骤2：生成结果", "status": "running"})
    writer({"progress": "步骤3：完成处理", "status": "completed"})
    writer({"custom_key": "处理查询完成"})
    return {
        "answer": "处理结果",
        "progress": state.get("progress", []) + ["处理完成"],
    }


app: CompiledStateGraph = (
    StateGraph(MyState)
    .add_node("node", node_with_custom_key)
    .add_edge(START, "node")
    .add_edge("node", END)
    .compile()
)
for chunk in app.stream({"question": "处理一下问题"}, stream_mode="custom"):
    print(chunk)
