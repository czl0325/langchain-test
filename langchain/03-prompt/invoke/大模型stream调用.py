"""
Demo：大模型 stream 调用（同步流式输出）

【功能】
  演示 stream 流式调用：模型边生成边返回，用 for 循环逐个打印内容块，
  实现类似 ChatGPT 的“打字机”逐字输出效果，而不是等全部生成完再一次性显示。

【知识点】
  1. model.stream(messages)：同步流式调用，返回一个迭代器（生成器），而非一次性结果
  2. for chunk in res：逐个消费流式数据块，每个 chunk 是 AIMessageChunk
  3. chunk.content：当前数据块的文本片段
  4. print(..., end="", flush=True)：不换行、强制刷新缓冲区，实现实时逐字显示
  5. 流式 vs 一次性：stream 降低首字延迟、改善用户体验，invoke 则需等待完整结果

【应用】
  聊天机器人、对话界面普遍采用流式输出，让用户更快看到响应、减少等待感；
  是构建交互式 AI 应用的重要技能。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

from langchain_core.messages import SystemMessage, HumanMessage
from langchain_ollama import ChatOllama

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)

messages = [
    SystemMessage(content="你叫小问，是一个乐于助人的AI人工助手。"),
    HumanMessage(content="你是谁？")
]

res = model.stream(messages)
print(f"响应类型:{type(res)}")
for chunk in res:
    print(chunk.content, end="", flush=True)
print("\n")
