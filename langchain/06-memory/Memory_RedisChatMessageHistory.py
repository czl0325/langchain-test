"""
Demo：RedisChatMessageHistory —— 用 Redis 持久化聊天历史

【功能】
  演示把聊天历史保存到 Redis（而非内存），实现跨进程、可持久化的记忆；
  提供一个 while 循环交互问答，输入 quit/exit/q 退出，每轮对话历史都写入 Redis。

【知识点】
  1. RedisChatMessageHistory：基于 Redis 存储聊天消息的历史类，重启程序后记忆仍在
  2. REDIS_URL = "redis://localhost:6380"：Redis 连接地址（注意端口是 6380）
  3. Redis.from_url(..., db=10)：直接操作 Redis 客户端，db=10 指定数据库
  4. 按 session_id 懒加载历史：store 字典缓存每个会话的 RedisChatMessageHistory 对象
  5. 交互式循环：input() 读取用户问题，q/quit/exit 结束对话
  6. redis_client.save()：触发 Redis 数据落盘（RDB 持久化）

【应用】
  生产环境聊天历史必须持久化到数据库/缓存，Redis 因高性能常用于会话存储；
  相比内存方案，重启不丢数据、支持多实例共享会话。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型；需启动 Redis 服务并监听 6380 端口。
"""

# 消息保存在内存中

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_message_histories import RedisChatMessageHistory
from langchain_core.runnables import RunnableConfig
from langchain_core.runnables.history import RunnableWithMessageHistory
from redis import Redis

REDIS_URL = "redis://localhost:6380"
redis_client = Redis.from_url(REDIS_URL, decode_responses=True, db=10)
model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
# 保存每个session的聊天历史
store = {}

def get_session_history(session_id: str) -> RedisChatMessageHistory:
    if session_id not in store:
        store[session_id] = RedisChatMessageHistory(
            session_id=session_id,
            url=REDIS_URL,
        )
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
while True:
    question = input("\n输入问题：")
    if question.lower() in ['quit', 'exit', 'q']:
        break
    res = runnable.invoke({"input": question}, config)
    print(f"AI回答：{res}")
    redis_client.save()
