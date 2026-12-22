"""
Demo：RAG 文档加载 —— TextLoader 加载 TXT 文件

【功能】
  演示用 TextLoader 加载纯文本（.txt）文件为 Document 对象列表，
  是 RAG（检索增强生成）流程的第一步：把外部文档读进程序。

【知识点】
  1. RAG 流程：加载(load) → 切分(split) → 向量化(embed) → 存储 → 检索 → 生成
  2. TextLoader：加载纯文本文档的加载器，需指定编码（这里 utf-8 支持中文）
  3. loader.load()：返回 Document 列表，每个含 page_content（内容）和 metadata（元数据）
  4. Document：LangChain 中文档的统一表示，是后续切分和向量化的输入

【应用】
  文档加载是构建知识库问答的起点，不同格式（txt/pdf/csv/docx）用不同 Loader，
  本系列 load 目录下的 demo 逐一演示各种格式。

【运行前提】
  需在脚本相对路径 assets/群体.txt 准备文本文件；无需连接模型。
"""

from langchain_community.document_loaders import TextLoader

file_path = "assets/群体.txt"
txt = TextLoader(file_path, "utf-8").load()
print(txt)
