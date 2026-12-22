"""
Demo：LangChain 连接 Ollama 本地模型

【功能】
  演示如何用 ChatOllama 连接本机 Ollama 服务并调用本地大模型（qwen3:8b）回答问题，
  是不依赖云端 API、完全在本地运行模型的最简示例。

【知识点】
  1. ChatOllama：langchain-ollama 包提供的聊天模型类，专门对接 Ollama 服务
  2. base_url="http://localhost:11434"：Ollama 默认本地服务地址与端口
  3. model="qwen3:8b"：指定本地已拉取的模型名称
  4. reasoning=False：关闭模型的推理/思考输出，只返回最终答案（针对带思考链的模型）
  5. model.invoke(字符串)：同步调用，返回 AIMessage 对象

【应用】
  本地模型无需联网、免 API Key，适合学习调试和隐私敏感场景；
  与云端模型（如前一个 HelloWorld demo）形成对比，便于理解 model_provider 的差异。

【运行前提】
  需安装 langchain-ollama；需本机安装并启动 Ollama，且已执行 ollama pull qwen3:8b 拉取模型。
"""

from langchain_ollama import ChatOllama

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
print(model.invoke("什么是LangChain，请用100字回答"))