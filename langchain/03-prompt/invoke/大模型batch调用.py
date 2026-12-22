"""
Demo：大模型 batch 调用（同步批量调用）

【功能】
  演示 batch 批量调用：把多个问题一次性提交给模型并行处理，
  相比逐个 invoke 循环调用，能显著减少总耗时，再通过 zip 把问题和答案对应打印。

【知识点】
  1. model.batch(questions)：同步批量调用，输入问题列表，返回结果列表（顺序一一对应）
  2. 批量 vs 循环 invoke：batch 内部可并发执行，适合处理多条互不依赖的输入
  3. zip(questions, res)：把两个等长列表配对遍历，同时拿到问题和答案
  4. 结果类型：batch 返回 AIMessage 列表，每项对应一个输入

【应用】
  批量打标、批量摘要、批量翻译、数据集评测等场景，用 batch 比循环调用更高效；
  是提升数据处理吞吐量的常用手段。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

from langchain_ollama import ChatOllama

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)

questions = [
    "fastapi框架有什么特点，请用100字回答？",
    "django和flask对比更有什么优势和缺点？",
    "解释下python的装饰器，100字以内。"
]

res = model.batch(questions)
print(f"响应类型:{type(res)}")
for q, r in zip(questions, res):
    print(f"问题：{q}，回答：{r}")
print("\n")