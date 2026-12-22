"""
Demo：大模型 ainvoke 调用（异步单次调用）

【功能】
  演示 invoke 的异步版本 ainvoke：在 async 函数中用 await 调用模型，
  对比同步版本，理解如何通过异步 I/O 提升并发性能。

【知识点】
  1. ainvoke：invoke 的异步版本，返回协程，需 await，避免阻塞事件循环
  2. async def / await：Python 协程语法，异步函数的定义与调用
  3. asyncio.run(main())：启动事件循环、运行异步主函数的标准入口
  4. if __name__ == "__main__"：模块作为脚本直接运行时才执行，作为库导入时不执行
  5. content_blocks：查看响应结构化内容，对比同步版 invoke 的输出

【应用】
  在 Web 服务（FastAPI 等）或需要同时处理大量请求时，异步调用能显著提高吞吐量；
  同步 invoke 适合脚本，异步 ainvoke 适合高并发服务。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

import asyncio

from langchain_core.messages import SystemMessage, HumanMessage
from langchain_ollama import ChatOllama

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)


async def main():
    res = await model.ainvoke("给一个python装饰器用法的简单示例")
    print(f"响应类型：{type(res)}")
    print(res.content_blocks)


if __name__ == "__main__":
    asyncio.run(main())