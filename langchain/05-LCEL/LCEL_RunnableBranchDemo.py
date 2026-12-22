"""
Demo：LCEL 分支链（RunnableBranch）—— 按条件路由到不同子链

【功能】
  演示 RunnableBranch 根据输入内容动态选择执行哪条子链：
  识别问题中的“日语/韩语/英语”关键词，路由到对应语言的翻译专家提示词链。

【知识点】
  1. RunnableBranch：条件分支组件，参数为 (条件函数, 子链) 元组列表 + 最后一个默认子链
  2. 条件函数：lambda x: determine_language(x) == "japanese"，返回 True 则走对应分支
  3. 默认分支：最后一个参数（无条件的子链），所有条件都不满足时执行
  4. 子链复用：每个分支都是 提示词 | model | parser 的独立链
  5. 顺序匹配：从上到下判断，命中第一个满足条件的分支即停止

【应用】
  按意图/语言/类型分流到不同处理逻辑（如客服路由、多语言处理），
  是构建智能路由、条件工作流的常用模式。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

# 分支链demo

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableBranch

english_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一位英语翻译专家，你叫小英"),
    ("human", "{question}")
])

japanese_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一位日语翻译专家，你叫小日"),
    ("human", "{question}")
])

korean_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一位韩语翻译专家，你叫小韩"),
    ("human", "{question}")
])

def determine_language(inputs):
    query = inputs["question"]
    if "日语" in query:
        return "japanese"
    elif "韩语" in query:
        return "korean"
    else:
        return "english"

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)

test_queries = [
    {"question": "请用英语翻译：见到你很开心"},
    {"question": "请用日语翻译：见到你很开心"},
    {"question": "请用韩语翻译：见到你很开心"},
]

parser = StrOutputParser()

chain = RunnableBranch(
    (lambda x: determine_language(x) == "japanese", japanese_prompt | model | parser),
    (lambda x: determine_language(x) == "korean", korean_prompt | model | parser),
    english_prompt | model | parser,  # type: ignore[arg-type]
)


for test_query in test_queries:
    lang = determine_language(test_query)
    if lang == "japanese":
        chatPromptTemplate = japanese_prompt
    elif lang == "korean":
        chatPromptTemplate = korean_prompt
    else:
        chatPromptTemplate = english_prompt
    format_messages = chatPromptTemplate.format_messages(**test_query)
    print(format_messages)
    for msg in format_messages:
        print(f"{msg.type}: {msg.content}")
    result = chain.invoke(test_query)
    print(result)
