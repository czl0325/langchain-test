"""
Demo：RunnableWithMessageHistory V2 —— 多会话隔离的内存历史

【功能】
  在上一个 demo 基础上改进：用全局 store 字典为每个 session_id 单独保存聊天历史，
  实现多用户/多会话之间的记忆隔离，并加入 system 提示词让回答更友好。

【知识点】
  1. store = {} + get_session_history(session_id)：按需为每个会话创建独立历史对象（懒加载）
  2. 会话隔离：不同 session_id 对应不同 InMemoryChatMessageHistory，互不串扰
  3. system 消息：在模板开头加入系统提示，明确 AI 角色与行为
  4. RunnableWithMessageHistory 从 history 子模块导入（与新版本路径兼容）
  5. 对比上一版：上一版所有会话共用同一 history，本版按会话区分，更贴近真实多用户场景

【应用】
  真实聊天系统需同时服务多个用户，会话隔离是必须具备的能力；
  本 demo 是“单会话记忆”到“多会话记忆”的关键进阶。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

# 消息保存在内存中

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables import RunnableConfig
from langchain_core.runnables.history import RunnableWithMessageHistory

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
# 保存每个session的聊天历史
store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]


prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个中文友好的AI助理，会根据上下文回答问题"),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])
parser = StrOutputParser()
chain = prompt | model | parser
runnable = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history",
)
config = RunnableConfig(configurable={"session_id": "user-001"})
result1 = runnable.invoke({"input": "我叫张三，我爱学习。"}, config)
print(result1)
result2 = runnable.invoke({"input": "我叫什么？我的爱好是什么？"}, config)
print(result2)