"""
Demo：用 LangGraph + MemorySaver 实现内存聊天记忆

【功能】
  演示用 LangGraph 的方式实现多轮对话记忆：
  用 MessagesState 承载消息、MemorySaver 作为检查点保存器，通过 thread_id 隔离会话，
  第二次提问时模型能回忆起之前“我叫张三、爱学习”的信息。

【知识点】
  1. MessagesState：LangGraph 内置状态类型，含 messages 字段，自动用 add_messages 归约
  2. StateGraph + call_model 节点：一个调用模型并返回 {"messages": response} 的最小图
  3. MemorySaver：检查点（checkpointer），把图的状态按 thread_id 持久化在内存
  4. graph.compile(checkpointer=memory)：编译时挂上检查点，图即具备记忆
  5. config={"configurable": {"thread_id": ...}}：用 thread_id 区分不同会话
  6. 对比 RunnableWithMessageHistory：这是 LangGraph 生态的记忆方案，功能更强大

【应用】
  LangGraph 的记忆通过 checkpointer 实现，可扩展到数据库持久化、时间旅行等高级特性，
  是构建有状态、可恢复 Agent 的基础。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型；需安装 langgraph。
"""

# 消息保存在内存中（使用 LangGraph）

from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, MessagesState, START
from langgraph.checkpoint.memory import MemorySaver

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)


def call_model(state: MessagesState):
    response = model.invoke(state["messages"])
    return {"messages": response}


graph = StateGraph(MessagesState) # type: ignore[arg-type]
graph.add_node("chat", call_model) # type: ignore[arg-type]
graph.add_edge(START, "chat")

memory = MemorySaver()
runnable = graph.compile(checkpointer=memory)

config = {"configurable": {"thread_id": "user-001"}}

result1 = runnable.invoke(
    {"messages": [{"role": "human", "content": "我叫张三，我爱学习。"}]},
    config,
)
print(result1["messages"][-1].content)

result2 = runnable.invoke(
    {"messages": [{"role": "human", "content": "我叫什么？我的爱好是什么？"}]},
    config,
)
print(result2["messages"][-1].content)
