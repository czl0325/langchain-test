"""
Demo：大模型 abatch 调用（异步批量调用）

【功能】
  演示 batch 的异步版本 abatch：在 async 函数中用 await 一次性批量提交多个问题，
  兼具“批量并行”与“异步非阻塞”，是高并发服务中批量处理的最优选择。

【知识点】
  1. model.abatch(questions)：异步批量调用，返回协程，需 await，得到结果列表
  2. asyncio.run(abatch_all())：启动事件循环运行异步主函数
  3. 六种调用方式全景：invoke / ainvoke / stream / astream / batch / abatch
  4. 异步 + 批量的组合优势：既不阻塞事件循环，又能并发处理多条输入

【应用】
  在异步 Web 服务中处理批量请求（如一次接口调用翻译多段文本）时，
  abatch 能最大化吞吐量且不影响其他并发请求。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

import asyncio

from langchain_ollama import ChatOllama

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)

questions = [
    "fastapi框架有什么特点，请用100字回答？",
    "django和flask对比更有什么优势和缺点？",
    "解释下python的装饰器，100字以内。"
]


async def abatch_all():
    res = await model.abatch(questions)
    for q, r in zip(questions, res):
        print(f"问题：{q}，回答：{r}")
    print("\n")

if __name__ == "__main__":
    asyncio.run(abatch_all())
