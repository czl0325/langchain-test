"""
Demo：递归字符切分器 —— 对 Document 切分（split_documents）

【功能】
  演示“加载文档 → 切分文档”的完整两步：用 TextLoader 加载 rag.txt，
  再用 RecursiveCharacterTextSplitter 把 Document 切成小块并打印。

【知识点】
  1. split_documents(documents)：切分 Document 列表（保留 metadata），区别于 split_text（切纯字符串）
  2. 保留元数据：切分后每个小块继承原 Document 的 metadata，便于溯源
  3. chunk_size=100 / chunk_overlap=30：块大小与重叠参数
  4. 完整前处理链路：load → split，是 RAG 数据准备的标准流程
  5. 对比上一个 demo：split_text 处理字符串，split_documents 处理 Document 对象

【应用】
  真实 RAG 中文档来自 Loader（带 metadata），因此 split_documents 更常用；
  保留元数据可在检索结果中显示来源，提升可解释性。

【运行前提】
  需在脚本同目录准备 rag.txt 文件；需安装 langchain-text-splitters；无需连接模型。
"""

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader

documents = TextLoader("rag.txt", "utf-8").load()
text_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=30, length_function=len)
splitter_documents = text_splitter.split_documents(documents)
print(f"分割文档数量：{len(splitter_documents)}")
for document in splitter_documents:
    print(f"文档片段大小：{len(document.page_content)}，文档内容：{document.page_content}")
