"""
Demo：LCEL 并行链（RunnableParallel）—— 同时执行多条子链

【功能】
  演示 RunnableParallel 让两条子链并行执行：同一主题分别用中文和英文介绍，
  结果按字典键（chinese / english）汇总返回，体会并行处理提升效率。

【知识点】
  1. RunnableParallel({"chinese": chain1, "english": chain2})：定义并行任务字典，键为结果字段名
  2. 并行执行：两条链共享同一输入 {"topic": ...}，同时运行、互不阻塞
  3. 结果聚合：返回一个字典，每个键对应一条子链的输出
  4. get_graph().print_ascii()：以 ASCII 图形展示链结构，便于可视化理解编排
  5. 字典简写形式：LCEL 中 {"key": chain} 本身就会被识别为 RunnableParallel

【应用】
  需要基于同一输入生成多个视角结果（多语言、多格式、多模型对比）时，
  并行链能同时执行、节省总耗时，是 RAG 中“检索+生成”等模式的底层结构。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

# 并行链

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel


model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)

prompt1 = ChatPromptTemplate.from_messages([
    ("system", "你是一个知识渊博的计算机专家，请用中文简短回答？"),
    ("human", "请简短介绍什么是{topic}？")
])
parser1 = StrOutputParser()
chain1 = prompt1 | model | parser1

prompt2 = ChatPromptTemplate.from_messages([
    ("system", "你是一个知识渊博的计算机专家，请用英文简短回答？"),
    ("human", "请简短介绍什么是{topic}？")
])
parser2 = StrOutputParser()
chain2 = prompt2 | model | parser2

parallel_chain = RunnableParallel({
    "chinese": chain1,
    "english": chain2
})
result = parallel_chain.invoke({"topic": "LangChain"})
print(result)

# 打印图形化结果
parallel_chain.get_graph().print_ascii()
