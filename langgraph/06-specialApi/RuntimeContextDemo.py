"""
Demo：Runtime Context —— 给节点传递运行时上下文

【功能】
  演示用 context_schema 定义运行时上下文类型（ContextScheme），
  节点通过 runtime.context 读取上下文（如 llm_provider），
  在 invoke 时传入 context 对象，实现“不改状态也能给节点传参”。

【知识点】
  1. @dataclass ContextScheme：用数据类定义运行时上下文结构
  2. StateGraph(MyState, context_schema=ContextScheme)：声明图的上下文类型
  3. 节点签名 (state, runtime: Runtime[ContextScheme])：第二个参数接收运行时对象
  4. runtime.context.llm_provider：读取传入的上下文值
  5. app.invoke(input, context=context)：调用时传入上下文对象
  6. 上下文 vs 状态：上下文是配置/依赖（不随执行变化），状态是业务数据（节点间流转）

【应用】
  运行时上下文适合传递“用户身份、租户配置、模型选择、数据库连接”等依赖，
  避免把它们塞进状态污染业务数据，是构建可配置、多租户应用的技巧。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from dataclasses import dataclass
from typing import TypedDict, Annotated

from langchain_core.messages import AIMessage, HumanMessage
from langgraph.graph import StateGraph, START, END
from langgraph.runtime import Runtime


class MyState(TypedDict):
    messages: Annotated[list, lambda x, y: x + y]
    response: str


@dataclass
class ContextScheme:
    llm_provider: str


def process_message(state: MyState, runtime: Runtime[ContextScheme]) -> dict:
    print("执行节点：process_message")
    last_message = state["messages"][-1].content if state["messages"] else ""
    llm_provider = runtime.context.llm_provider
    return { "messages": [AIMessage(f"process_message收到：{llm_provider}") ]}




def generate_response(state: MyState, runtime: Runtime[ContextScheme]) -> dict:
    print("执行节点：generate_response")
    last_message = state["messages"][-1].content if state["messages"] else ""
    llm_provider = runtime.context.llm_provider
    return {"messages": [AIMessage(f"generate_response收到：{llm_provider}")]}

context = ContextScheme(llm_provider="test")
builder = StateGraph(MyState, context_schema=ContextScheme)
builder.add_node("process_message", process_message)
builder.add_node("generate_response", generate_response)
builder.add_edge(START, "process_message")
builder.add_edge("process_message", "generate_response")
builder.add_edge("generate_response", END)
app = builder.compile()
result = app.invoke({"messages": [HumanMessage("hello")]}, context=context)
print(result)
