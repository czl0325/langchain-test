"""
Demo：大模型 invoke 调用（同步单次调用）

【功能】
  演示模型最基础的调用方式 invoke：用 SystemMessage 设定“法律助手”角色边界，
  用 HumanMessage 提出问题，一次性同步获取完整响应，并打印响应类型、内容与内容块。

【知识点】
  1. SystemMessage：系统消息，用于设定 AI 的身份、行为和回答范围（通常放在消息列表首位）
  2. HumanMessage：用户消息，代表用户的输入
  3. messages 列表：按顺序组织的多轮对话消息，体现“角色 + 内容”的消息结构
  4. model.invoke(messages)：同步单次调用，返回完整的 AIMessage
  5. res.content：响应中的文本内容
  6. res.content_blocks：响应的结构化内容块（可包含文本、推理、工具调用等）

【应用】
  invoke 是 LangChain 最常用、最基础的调用方式，适合一次性问答；
  通过 SystemMessage 约束角色是提示词工程的核心技巧（本例用“只答法律问题”演示边界约束）。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

from langchain_core.messages import SystemMessage, HumanMessage
from langchain_ollama import ChatOllama

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)

messages = [
    SystemMessage(content="你是一个法律助手，只回答法律问题。超出范围的统一回答：非法律问题无可奉告"),
    HumanMessage(content="2+3=?")
]

res = model.invoke(messages)
print(f"响应类型:{type(res)}")
print(res.content)
print(res.content_blocks)
