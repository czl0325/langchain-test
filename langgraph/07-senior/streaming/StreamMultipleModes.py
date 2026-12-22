"""
Demo：多种流式模式对比（values / updates / 混合 / debug）

【功能】
  演示一个三节点图（think → respond → reflect）的四种流式模式：
  依次用 values、updates、["updates","values"] 混合、debug 模式打印执行过程，全面对比输出格式。

【知识点】
  1. stream_mode="values"：每步完整状态快照
  2. stream_mode="updates"：每步增量更新
  3. stream_mode=["updates", "values"]：同时请求多种模式，产出 (mode, data) 元组
  4. stream_mode="debug"：调试模式，含节点输入、时间戳等详细信息
  5. 三节点图：think 生成步骤、respond 生成答案与置信度、reflect 反思评估
  6. 状态字段逐步累积（steps、answer、confidence）

【应用】
  不同流式模式服务于不同需求：values 看全貌、updates 看增量、debug 排查问题；
  掌握多模式能灵活满足 UI 展示与调试需求。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict
from datetime import datetime

from langgraph.graph.state import CompiledStateGraph, StateGraph, START, END


class MyState(TypedDict, total=False):
    question: str
    answer: str
    confidence: float
    steps: list


def think(state: MyState) -> MyState:
    question = state['question']
    steps = [f"分析问题：{question}", "检索相关知识", "生成答案"]
    return {"steps": steps}


def respond(state: MyState) -> MyState:
    question = state['question']
    if "天气" in question:
        answer = "今天天气晴朗"
        confidence = 0.9
    elif "时间" in question:
        answer = f"现在是{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        confidence = 1
    else:
        answer = "这是一个很好的问题"
        confidence = 0.7
    return {"answer": answer, "confidence": confidence}


def reflect(state: MyState) -> MyState:
    answer = state['answer']
    confidence = state['confidence']
    steps = state.get('steps', [])

    steps.append(f"验证答案：{answer}")
    steps.append(f"置信度评估：{confidence}")
    if confidence > 0.8:
        conclusion = "高置信度答案"
    elif confidence > 0.5:
        conclusion = "中等置信度答案"
    else:
        conclusion = "低置信度答案"
    steps.append(f"结论：{conclusion}")
    return {"steps": steps}


app: CompiledStateGraph = (
    StateGraph(MyState)
    .add_node("think", think)
    .add_node("respond", respond)
    .add_node("reflect", reflect)
    .add_edge(START, "think")
    .add_edge("think", "respond")
    .add_edge("respond", "reflect")
    .add_edge("reflect", END)
    .compile()
)
input_value = {
    "question": "现在什么时间",
    "answer": "",
    "confidence": 0.0,
    "steps": []
}

for chunk in app.stream(input_value, stream_mode="values"):
    print(chunk)
print("=" * 200)
for chunk in app.stream(input_value, stream_mode="updates"):
    print(chunk)
print("=" * 200)
for chunk in app.stream(input_value, stream_mode=["updates", "values"]):
    print(chunk)
print("=" * 200)
for chunk in app.stream(input_value, stream_mode="debug"):
    print(chunk)