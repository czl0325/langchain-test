"""
Demo：Redis 向量库相似度检索（similarity_search_with_score）

【功能】
  演示对已建立的 Redis 向量库发起语义检索：
  输入“我喜欢用什么手机?”，返回最相似的文档及距离分数，并换算成相似度打印。

【知识点】
  1. similarity_search_with_score(query)：返回 (Document, distance) 列表，按相关度排序
  2. 距离 vs 相似度：Redis 返回的 score 是距离，越小心越相似；用 1 - score 转成相似度（越大越相似）
  3. 语义检索：即使查询词与文档措辞不同（“手机” vs “iPhone”），也能靠向量相似度命中
  4. metadata 返回：结果带 seg_id 等元数据，可追溯来源
  5. 与上一个 demo 配合：那个负责写入，这个负责检索

【应用】
  这是 RAG 的“检索”环节：从知识库找出与问题最相关的文档片段，
  供大模型参考生成答案，是知识库问答的核心步骤。

【运行前提】
  需先运行 RedisVectorStore.py 等写入过数据到索引 segments；
  需本机启动 Ollama（embeddinggemma-2:440m）与 Redis（6380 端口）。
"""

from langchain_ollama import OllamaEmbeddings
from langchain_redis import RedisConfig, RedisVectorStore

model = OllamaEmbeddings(base_url="http://localhost:11434", model="embeddinggemma-2:440m")
config = RedisConfig(
    index_name="segments",
    redis_url="redis://localhost:6380",
    indexing_algorithm="HNSW",
    embedding_dimensions=768,
)
vector_store = RedisVectorStore(model, config=config)
query = "我喜欢用什么手机?"
result = vector_store.similarity_search_with_score(query)
print("查询结果：")
for i, (doc, score) in enumerate(result, 1):
    similarity = 1 - score
    print(f"结果：{i}")
    print(f"内容：{doc.page_content}")
    print(f"元数据：{doc.metadata}")
    print(f"相似度：{similarity:.4f}")
