"""
Demo：LangGraph 业务计算图 —— 用 dict 作状态的加减运算

【功能】
  演示直接用 dict 作为状态类型（而非 TypedDict）构建图：
  add 节点对 x 加 1，sub 节点对 x 减 2，串行执行后打印结果。

【知识点】
  1. StateGraph(dict)：状态类型可以是普通 dict，快速原型时更省事
  2. 节点通过返回 {"x": ...} 更新状态，下一节点通过 state["x"] 读取
  3. 节点函数打印收到的 state，便于观察状态在节点间的流转
  4. 串行边：START → add → sub → END
  5. 对比 TypedDict 版：dict 灵活但无类型提示，TypedDict 更规范

【应用】
  展示 LangGraph 处理普通业务计算（非 LLM 场景）的能力，
  LangGraph 本质是“状态机工作流”，不局限于 AI 应用。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict
from langgraph.graph import StateGraph, START, END


def add(state) -> dict:
    print(f"加法节点收到的初始值是:{state}")
    return {"x": state["x"] + 1}


def sub(state) -> dict:
    print(f"减法节点收到的初始值是:{state}")
    return {"x": state["x"] -2 }


graph = StateGraph(dict)
graph.add_node("add", add)
graph.add_node("sub", sub)

graph.add_edge(START, "add")
graph.add_edge("add", "sub")
graph.add_edge("sub", END)

app = graph.compile()

result = app.invoke({"x": 5})
print(result)
