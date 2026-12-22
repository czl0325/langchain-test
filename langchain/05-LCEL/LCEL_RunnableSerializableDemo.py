"""
Demo：用 RunnableLambda 连接两条链（链式组合与数据转换）

【功能】
  演示把两条独立的 LCEL 链串联起来：第一条链先用模型解释概念（中文），
  中间用 RunnableLambda 把字符串结果包装成下一条链需要的字典格式，
  第二条链再把内容翻译成英文，展示“链套链”的组合能力。

【知识点】
  1. 链的组合：chain1 | RunnableLambda(...) | chain2，链本身也是 Runnable，可继续用 | 拼接
  2. RunnableLambda(lambda content: {"input": content})：把上一步的字符串转成下一步所需的字典
  3. 数据格式适配：LCEL 链间传递时，下游模板需要字典键名，="{input}" 对应 input 键
  4. 类型转换的必要性：StrOutputParser 输出字符串，而下游 prompt 需要 dict，需显式转换

【应用】
  复杂任务常需拆成多步链（如“先摘要再翻译”“先生成再润色”），
  用 RunnableLambda 做中间格式转换是串联多链的 glue 代码，非常常用。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

# 串行链demo

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)

prompt1 = ChatPromptTemplate.from_messages([
    ("system", "你是一个知识渊博的计算机专家，请用中文简短回答"),
    ("human", "请回答什么是{topic}")
])
parser1 = StrOutputParser()

chain1 = prompt1 | model | parser1
# result1 = chain1.invoke({"topic": "LangChain"})
# print(result1)

prompt2 = ChatPromptTemplate.from_messages([
    ("system", "你是一个翻译助手，请将用户输入内容翻译成英文"),
    ("human", "{input}")
])
parser2 = StrOutputParser()

chain2 = prompt2 | model | parser2

full_chain = chain1 | RunnableLambda(lambda content: {"input": content}) | chain2
result = full_chain.invoke({"topic": "LangChain"})
print(result)
