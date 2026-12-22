"""
Demo：RunnableLambda 函数链 —— 把普通函数包装进 LCEL 链

【功能】
  演示用 RunnableLambda 把普通 Python 函数 print_debugger 包装成 Runnable，
  插入链中做调试：打印上一步的中间结果，再包装成下游需要的格式继续传递。

【知识点】
  1. RunnableLambda(func)：把任意函数包装成可接入 LCEL 管道的组件
  2. 调试插桩：print_debugger 接收上一步输出、打印后 return {"input": x} 传给下一步
  3. 函数在链中的位置：chain1 | debugger_node | chain2，中间节点可观察/转换数据
  4. 与直接 lambda 的区别：RunnableLambda 让函数具备 invoke/stream 等 Runnable 接口
  5. 中间结果可观测：串链调试时插入打印节点，是排查链数据流的实用技巧

【应用】
  复杂链调试困难时，用 RunnableLambda 插入日志/转换节点能清晰看到每步数据，
  也是在数据进入下游前做清洗、格式化的标准做法。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

# 函数链demo

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)

def print_debugger(x):
    print(f"中间结果：{x}")
    return {"input": x}

prompt1 = ChatPromptTemplate.from_messages([
    ("system", "你是一个知识渊博的计算机专家，请用中文简短回答"),
    ("human", "请回答什么是{topic}")
])
parser1 = StrOutputParser()
chain1 = prompt1 | model | parser1

prompt2 = ChatPromptTemplate.from_messages([
    ("system", "你是一个翻译助手，请将用户输入内容翻译成英文"),
    ("human", "{input}")
])
parser2 = StrOutputParser()
chain2 = prompt2 | model | parser2

debugger_node = RunnableLambda(print_debugger)

full_chain = chain1 | debugger_node | chain2
result = full_chain.invoke({"topic": "LangChain"})
print(result)
