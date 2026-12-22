"""
Demo：把文本向量存入 Redis 向量库并做相似度检索

【功能】
  演示完整的向量存储流程：构造 Document → 内容哈希生成稳定 ID → 增量写入 Redis 向量库 →
  转成 retriever 做语义检索，找到与问题最相关的文档。

【知识点】
  1. Document：LangChain 文档对象，含 page_content（正文）和 metadata（元数据）
  2. 内容哈希 ID：用 md5(text) 作文档 ID，保证同一文本稳定对应同一 key，避免重复写入
  3. 增量写入：先 get_by_ids 查已存在的 ID，只写入新文档（幂等，可重复运行）
  4. RedisConfig：配置索引名、Redis 地址、HNSW 索引算法、向量维度（768）
  5. RedisVectorStore：LangChain 的 Redis 向量存储封装
  6. as_retriever(search_kwargs={"k": 2})：转成检索器，返回最相似的 2 条
  7. retriever.invoke(question)：根据问题语义检索相关文档

【应用】
  这是 RAG 的“索引构建 + 检索”环节：文档向量化存储、稳定 ID 增量更新、
  语义检索，是知识库问答系统的核心数据层。

【运行前提】
  需本机启动 Ollama 并拉取 embeddinggemma-2:440m；需启动 Redis 并监听 6380 端口；
  需安装 langchain-redis、redis。
"""

import hashlib

from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings
from langchain_redis import RedisConfig, RedisVectorStore

embedding = OllamaEmbeddings(base_url="http://localhost:11434", model="embeddinggemma-2:440m")
texts = [
    "通义千问是阿里巴巴研发的大语言模型。",
    "Redis是一个高性能的键值存储系统，支持向量检索。",
    "LangChain 可以轻松集成各种大模型和向量数据库。",
]
documents = [Document(page_content=text, metadata={"source": "manual"}) for text in texts]


def text_id(text: str) -> str:
    """内容哈希作为稳定 ID：同一段文本永远对应同一个 Redis key"""
    return hashlib.md5(text.encode("utf-8")).hexdigest()


config = RedisConfig(
    index_name="my_index11",
    redis_url="redis://localhost:6380",
    indexing_algorithm="HNSW",
    embedding_dimensions=768,
)
vector_store = RedisVectorStore(embeddings=embedding, config=config)

# 已存在的跳过，只写入新增的
ids = [text_id(t) for t in texts]
existing = {doc.id for doc in vector_store.get_by_ids(ids)}
new_docs = [doc for doc, id_ in zip(documents, ids) if id_ not in existing]

if new_docs:
    new_ids = [text_id(doc.page_content) for doc in new_docs]
    vector_store.add_documents(new_docs, ids=new_ids)
    print(f"新增 {len(new_docs)} 条文档")
else:
    print("没有新文档，跳过写入")

retriever = vector_store.as_retriever(search_kwargs={"k": 2})
for res in retriever.invoke("LangChain和redis怎么结合？"):
    print(res.page_content)
