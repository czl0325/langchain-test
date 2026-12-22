"""
Demo：LangGraph + Redis 检查点实现带记忆的对话图

【功能】
  演示一个调用大模型的图节点 model_node，并用 RedisSaver 作为检查点持久化状态：
  同一 thread_id 下连续两次提问，模型能记住第一轮“我叫张三”的信息。

【知识点】
  1. messages: Annotated[list, add_messages]：消息字段用 add_messages 归约器自动追加
  2. model_node：调用 ChatOllama 处理 state["messages"]，返回 {"messages": [reply]}
  3. RedisSaver(redis_url=...)：把图状态（检查点）持久化到 Redis 的检查点保存器
  4. memory.setup()：初始化 Redis 检查点所需的索引结构
  5. graph.compile(checkpointer=memory)：编译时挂上检查点，图具备记忆与恢复能力
  6. config={"configurable": {"thread_id": "1"}}：thread_id 隔离不同会话
  7. 对比 LangChain 的 RunnableWithMessageHistory：这是 LangGraph 生态的记忆方案

【应用】
  用 LangGraph 构建有状态、可持久化的对话系统，是生产级聊天 Agent 的基础；
  Redis 持久化支持多实例共享、程序重启不丢记忆。

【运行前提】
  需启动 Ollama 并拉取 qwen3:8b；需启动 Redis 监听 6380 端口；需安装 langgraph-checkpoint-redis 相关依赖。
"""

from typing import TypedDict, Annotated

from langchain_core.runnables import RunnableConfig
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.redis import RedisSaver
from langchain_ollama import ChatOllama


class HelloState(TypedDict):
    messages: Annotated[list, add_messages]

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
def model_node(state: HelloState) -> dict:
    print(f"收到消息：{state["messages"]}")
    reply = model.invoke(state["messages"])
    print(f"回复：{[reply]}")
    return {"messages": [reply]}



graph = StateGraph(HelloState)
graph.add_node("model_node", model_node)

graph.add_edge(START, "model_node")
graph.add_edge("model_node", END)

memory = RedisSaver(redis_url="redis://localhost:6380")
memory.setup()
app = graph.compile(checkpointer=memory)

config: RunnableConfig = RunnableConfig(configurable={"thread_id": "1"})
result = app.invoke({"messages": "我叫张三，你叫什么？"}, config)
print(result)
result = app.invoke({"messages": "我叫什么？"}, config)
print(result)
