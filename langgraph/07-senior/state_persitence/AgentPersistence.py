"""
Demo：给 Agent 加 SQLite 持久化记忆

【功能】
  演示用 create_agent 创建智能体时挂上 SqliteSaver 检查点：
  同一 thread_id 下两轮对话，第二轮“我叫什么？我喜欢什么？”智能体能回忆起第一轮“我叫张三，热爱足球”。

【知识点】
  1. create_agent(model, checkpointer=saver)：创建带检查点的智能体（LangChain 1.x 新 API）
  2. SqliteSaver + sqlite3.connect('chat.db')：把对话状态存到 SQLite 文件
  3. config thread_id：区分不同会话的记忆
  4. agent.invoke({"messages": [...]}, config)：带配置调用，自动读写历史
  5. msg["messages"][-1].pretty_print()：格式化打印最后一条消息
  6. 对比 06-memory 的 RedisChatMessageHistory：这是 LangGraph 检查点方案，功能更强

【应用】
  让聊天 Agent 具备跨轮、跨进程记忆，是构建有状态智能体的常见做法；
  检查点方案还支持时间旅行、断点恢复等高级能力。

【运行前提】
  需启动 Ollama 并拉取 qwen3:8b；需安装 langgraph-checkpoint-sqlite；会在本地生成 chat.db。
"""

import sqlite3
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langgraph.checkpoint.sqlite import SqliteSaver

conn = sqlite3.connect('chat.db', check_same_thread=False)
saver = SqliteSaver(conn)
model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
agent = create_agent(model, checkpointer=saver)
config = { "configurable": { "thread_id": "user-001" } }
msg1 = agent.invoke({"messages": ["你好，我叫张三，热爱足球。"]}, config)
msg1["messages"][-1].pretty_print()
msg2 = agent.invoke({"messages": ["我叫什么？我喜欢什么？"]}, config)
msg2["messages"][-1].pretty_print()
conn.close()
