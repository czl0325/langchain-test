"""
Demo：SQLite 检查点 —— 把状态持久化到本地数据库

【功能】
  演示用 SqliteSaver 把图状态保存到 SQLite 数据库文件（sqlite_data.db）：
  执行前后分别用 get_state 查看状态，体会数据库持久化与内存检查点的区别。

【知识点】
  1. SqliteSaver：把检查点存入 SQLite 的保存器，程序重启后状态仍在
  2. sqlite3.connect('sqlite_data.db', check_same_thread=False)：创建连接，关闭线程检查
  3. saver = SqliteSaver(conn)：用连接构造保存器
  4. app.get_state(config)：执行前后查看状态变化
  5. conn.close()：用完关闭数据库连接（资源管理）
  6. 对比 InMemorySaver：内存版重启丢失，SQLite 版可持久化

【应用】
  生产环境需把 Agent 状态持久化到数据库，SQLite 轻量适合本地/单机，
  是理解持久化检查点的入门示例（分布式场景可换 PostgresSaver）。

【运行前提】
  需安装 langgraph-checkpoint-sqlite（requirements.txt 中已列）；无需连接模型；会在本地生成 sqlite_data.db。
"""

import operator
from typing import TypedDict, Annotated
from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3

from langgraph.graph import StateGraph, START, END


class MyState(TypedDict, total=False):
    messages: Annotated[list, operator.add]


def node_one(state: MyState) -> MyState:
    return { "messages": ["abc", "edf"] }

conn = sqlite3.connect('sqlite_data.db', check_same_thread=False)
saver = SqliteSaver(conn)
builder = StateGraph(MyState)
builder.add_node("node_one", node_one)
builder.add_edge(START, "node_one")
builder.add_edge("node_one", END)
app = builder.compile(checkpointer=saver)
config = { "configurable": { "thread_id": "user-001" } }
print(f"初始状态：{app.get_state(config)}")
result = app.invoke({"messages": []}, config)
print(f"执行结果：{result}")
print(f"执行后的状态：{app.get_state(config)}")
conn.close()
