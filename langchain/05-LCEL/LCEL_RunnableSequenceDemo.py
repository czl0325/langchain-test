"""
Demo：LCEL 串行链（RunnableSequence）—— 管道符 | 的核心用法

【功能】
  演示 LCEL（LangChain Expression Language）最核心的管道符 | 用法，
  把「提示词模板 → 大模型 → 输出解析器」串成一条链，实现从输入变量到纯文本结果的完整流程。

【知识点】
  1. ChatPromptTemplate.from_messages：用 (role, content) 元组定义系统/用户消息，{变量} 为占位符
  2. LCEL 管道符 |：把多个 Runnable 组件按顺序组合成一条 RunnableSequence
  3. StrOutputParser：把 AIMessage 解析为纯字符串
  4. chain.invoke(dict)：一次性调用整条链，传入模板变量字典
  5. 组合优于继承：各组件解耦、可单独复用，是 LangChain 现代写法的核心思想

【应用】
  这是 LangChain 最基础、最常用的编排模式，RAG、Agent 等复杂应用都建立在 LCEL 链之上。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

# 串行链demo

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个{role}，请简短回答我的问题？"),
    ("human", "请回答：{question}")
])

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)

parser = StrOutputParser()

chain = chat_prompt | model | parser
result = chain.invoke({"role": "AI助手", "question": "什么是LangChain，100字以内回答"})
print(result)