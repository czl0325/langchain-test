"""
Demo：完整 RAG 链 —— 文档加载、切分、向量化、检索、生成

【功能】
  演示 RAG（检索增强生成）的完整端到端流程：
  加载 Word 文档 → 切分 → 向量化存入 Redis → 构建 retriever →
  用提示词模板把检索到的上下文和问题组合 → 交给大模型生成答案。
  用户问“0026和0034各是什么意思”，模型基于文档内容回答故障码含义。

【知识点】
  1. Docx2txtLoader：加载 .docx 文档（故障代码.docx）
  2. Redis 清理旧索引：用 FT.DROPINDEX 删除旧索引（try/except 容错）
  3. RecursiveCharacterTextSplitter：chunk_size=500、chunk_overlap=50 切分文档
  4. RedisVectorStore.from_documents：文档向量化并写入 Redis 向量库（HNSW 索引，768 维）
  5. as_retriever(search_kwargs={"k": 3})：检索最相关的 3 个片段
  6. PromptTemplate：提示词要求“仅依据提供文本回答，否则说抱歉”，防止模型幻觉
  7. LCEL 组合：{"context": retriever, "question": RunnablePassthrough()} | prompt | llm
  8. RunnablePassthrough：把输入原样传给 question 字段

【应用】
  这是最完整的 RAG 实战范例，覆盖知识库问答的所有环节；
  “仅基于上下文回答”的提示词设计是抑制幻觉的关键技巧。

【运行前提】
  需启动 Ollama 并拉取 qwen3:8b 与 embeddinggemma-2:440m；需启动 Redis 监听 6380 端口；
  需同目录准备“故障代码.docx”文件。
"""

import os
import redis
from langchain_core.runnables import RunnablePassthrough
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaEmbeddings
from langchain_redis import RedisConfig, RedisVectorStore
from langchain_community.document_loaders import Docx2txtLoader
from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter
from langchain_ollama import ChatOllama

llm = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
model = OllamaEmbeddings(base_url="http://localhost:11434", model="embeddinggemma-2:440m")
config = RedisConfig(
    index_name="error_code",
    redis_url="redis://localhost:6380",
    indexing_algorithm="HNSW",
    embedding_dimensions=768,
)

# 清理旧索引
r = redis.Redis(host='localhost', port=6380, decode_responses=True)
try:
    r.execute_command('FT.DROPINDEX', 'error_code', 'DD')
    print("已清理旧索引")
except:
    pass

script_dir = os.path.dirname(os.path.abspath(__file__))
docx_path = os.path.join(script_dir, "故障代码.docx")
documents = Docx2txtLoader(docx_path).load()

# text_splitter = CharacterTextSplitter(chunk_size=2000, chunk_overlap=100, separator="\n", length_function=len)
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50, length_function=len)
texts = text_splitter.split_documents(documents)
print(f"文档个数：{len(texts)}")

vector_store = RedisVectorStore.from_documents(
    documents=texts,
    embedding=model,
    config=config
)
retriever = vector_store.as_retriever(search_kwargs={"k": 3})

prompt_template = """
请使用一下提供的文本内容来回答问题，仅使用提供的文本信息，如果文本内没有相关信息，请回答：抱歉，提供的文本没有这个信息。
文本内容：{context}
问题：{question}
回答：
"""
prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
rag_chain = (
    { "context": retriever, "question": RunnablePassthrough() } | prompt | llm
)
result = rag_chain.invoke("0026和0034各是什么意思")
print(result.content)
