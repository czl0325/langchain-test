"""
Demo：大模型 astream 调用（异步流式输出）

【功能】
  演示 stream 的异步版本 astream：在 async 函数中用 async for 逐个消费流式数据块，
  兼具“流式低延迟”和“异步非阻塞”两个特性，是高并发聊天服务的推荐调用方式。

【知识点】
  1. model.astream(messages)：异步流式调用，返回异步迭代器
  2. async for chunk in res：异步遍历流式数据块，配合 await 使用不阻塞事件循环
  3. asyncio.run(async_stream_all())：启动事件循环运行异步主函数
  4. 四种调用方式对比：invoke（同步单次）/ ainvoke（异步单次）/ stream（同步流式）/ astream（异步流式）
  5. flush=True：强制刷新输出缓冲，保证逐字实时显示

【应用】
  异步流式是生产级聊天应用（如 FastAPI + SSE/WebSocket）的标准做法，
  既让用户体验流畅，又能让服务器同时服务更多并发连接。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

import asyncio

from langchain_core.messages import SystemMessage, HumanMessage
from langchain_ollama import ChatOllama

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)

messages = [
    SystemMessage(content="你叫小问，是一个乐于助人的AI人工助手。"),
    HumanMessage(content="你是谁？")
]

async def async_stream_all():
    res = model.astream(messages)
    print(f"响应类型：{type(res)}")
    async for chunk in res:
        print(chunk.content, end="", flush=True)
    print("\n")

if __name__ == "__main__":
    asyncio.run(async_stream_all())
