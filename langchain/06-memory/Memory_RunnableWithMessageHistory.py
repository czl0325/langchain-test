"""
Demo：RunnableWithMessageHistory —— 单一会话的内存聊天历史

【功能】
  演示用 RunnableWithMessageHistory 给普通链加上“记忆”能力：
  同一个 session_id 下，第二次提问时模型能记住第一次对话中“我叫张三、爱学习”的信息。

【知识点】
  1. InMemoryChatMessageHistory：把聊天消息保存在进程内存中的历史存储
  2. MessagesPlaceholder(variable_name="history")：模板中预留历史消息插入位置
  3. RunnableWithMessageHistory：包装链，自动读写历史、注入 history 变量
  4. get_session_history=lambda session_id: history：按会话 ID 获取历史存储的函数
  5. input_messages_key / history_messages_key：告诉包装器输入和历史的键名
  6. RunnableConfig(configurable={"session_id": ...})：通过配置指定会话，隔离不同用户
  7. history.clear()：清空历史，避免重复运行累积旧数据

【应用】
  这是给无状态链增加多轮对话能力的基础方案，是聊天机器人记忆功能的入门。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

# 消息保存在内存中

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables import RunnableWithMessageHistory, RunnableConfig

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)

prompt = ChatPromptTemplate.from_messages([
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])
parser = StrOutputParser()
chain = prompt | model | parser
history = InMemoryChatMessageHistory()
runnable = RunnableWithMessageHistory(
    chain,
    get_session_history=lambda session_id: history,
    input_messages_key="input",
    history_messages_key="history",
)
history.clear()
config = RunnableConfig(configurable={"session_id": "user-001"})
result1 = runnable.invoke({"input": "我叫张三，我爱学习。"}, config)
print(result1)
result2 = runnable.invoke({"input": "我叫什么？我的爱好是什么？"}, config)
print(result2)