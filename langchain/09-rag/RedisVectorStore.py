"""
Demo：文本向量化并写入 Redis 向量库（add_texts）

【功能】
  演示把三段英文文本向量化后写入 Redis 向量库：
  先打印每段文本的向量信息，再用内容哈希作稳定 ID，增量写入（已存在的跳过）。

【知识点】
  1. embed_documents：批量文本向量化，打印向量长度与前 5 维，直观观察向量
  2. RedisConfig：index_name、redis_url、HNSW 索引算法、embedding_dimensions=768
  3. 稳定 ID + 增量写入：get_by_ids 查已存在，只写新增，避免重复（幂等）
  4. add_texts(texts, ids, metadatas)：直接添加文本（内部自动向量化），区别于 add_documents
  5. metadata：附加元数据（seg_id），检索时可一起返回

【应用】
  这是 RAG 的“索引构建”环节：把文本向量化存入向量数据库供后续检索；
  增量写入策略保证可重复运行、不产生重复数据。

【运行前提】
  需本机启动 Ollama 并拉取 embeddinggemma-2:440m；需启动 Redis 监听 6380 端口；需安装 langchain-redis。
"""

import hashlib

from langchain_ollama import OllamaEmbeddings
from langchain_redis import RedisConfig, RedisVectorStore

model = OllamaEmbeddings(base_url="http://localhost:11434", model="embeddinggemma-2:440m")
texts = [
    "I like to eat apples.",
    "Apples are my favorite fruit to eat. ",
    "I like using an iPhone.",
]
embedding = model.embed_documents(texts)
for i, vec in enumerate(embedding, 1):
    print(f"文本：{i}:{texts[i-1]}")
    print(f"向量长度：{len(vec)}")
    print(f"前5个向量：{vec[:5]}\n")

metadata = [{"seg_id": 1}, {"seg_id": 2}, {"seg_id": 3}]


def text_id(text: str) -> str:
    """内容哈希作为稳定 ID：同一段文本永远对应同一个 Redis key"""
    return hashlib.md5(text.encode("utf-8")).hexdigest()


config = RedisConfig(
    index_name="segments",
    redis_url="redis://localhost:6380",
    indexing_algorithm="HNSW",
    embedding_dimensions=768,
)
vector_store = RedisVectorStore(model, config=config)

# 已存在的跳过，只写入新增的
ids = [text_id(t) for t in texts]
existing = {doc.id for doc in vector_store.get_by_ids(ids)}
new_docs = [doc for doc, id_ in zip(texts, ids) if id_ not in existing]

if new_docs:
    new_ids = [text_id(doc) for doc in new_docs]
    ids = vector_store.add_texts(new_docs, ids=new_ids, metadatas=metadata)
    print(ids)
else:
    print("没有新文档，跳过写入")
