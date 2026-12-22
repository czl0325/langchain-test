"""
Demo：文本向量化基础（embed_query 与 embed_documents）

【功能】
  演示嵌入模型的两种核心方法：embed_query 对单条查询文本向量化、
  embed_documents 对多条文档批量向量化，并打印向量维度和数量。

【知识点】
  1. embed_query(input_text)：把单条文本转成向量，常用于“查询”文本
  2. embed_documents([...])：批量把多条文本转成向量列表，常用于“文档”文本
  3. 向量维度：每个文本被表示为固定长度（如 768 维）的浮点数组
  4. 查询 vs 文档：语义检索中通常分开调用，模型内部可能有不同处理
  5. 文件虽导入 dashscope，但实际用的是本地 Ollama 嵌入模型，可对比理解云端/本地嵌入

【应用】
  任何向量检索的第一步都是把文本转成向量，
  区分 query 与 document 两类嵌入是构建 RAG 系统的基础操作。

【运行前提】
  需本机启动 Ollama 并拉取 embeddinggemma-2:440m 嵌入模型。
"""

from langchain_ollama import OllamaEmbeddings
import dashscope

embeddings = OllamaEmbeddings(base_url="http://localhost:11434", model="embeddinggemma-2:440m")

input_text = "this is a test document"
res = embeddings.embed_query(input_text)
print(f"向量维度: {len(res)}")

doc_results = embeddings.embed_documents([
    "Hi there!",
    "Oh, Hello!",
    "What your name?",
    "My friend call me world",
    "Hello World!",
])
print(doc_results)
print(f"文本向量数量：{len(doc_results)}，向量长度：{len(doc_results[0])}")