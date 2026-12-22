"""
Demo：RAG 文档加载 —— Docx2txtLoader 加载 Word 文档

【功能】
  演示用 Docx2txtLoader 加载 .docx（Word）文档为 Document 列表。

【知识点】
  1. Docx2txtLoader：专门加载 Word（.docx）文件的加载器
  2. 与 TextLoader/PyPDFLoader 对比：不同文档格式对应不同 Loader，统一输出 Document 列表
  3. load() 返回 Document：page_content 是提取的文本，metadata 含来源信息
  4. # type: ignore 注释：抑制静态类型检查告警，不影响运行

【应用】
  Word 是企业内部文档的主流格式（手册、制度、方案），
  用该 Loader 加载后即可纳入 RAG 知识库。

【运行前提】
  需安装 python-docx（requirements.txt 中已列）；需在相对路径 assets/钉钉开发参考手册.docx 准备文件；无需连接模型。
"""

from langchain_community.document_loaders import Docx2txtLoader

file_path = "assets/钉钉开发参考手册.docx"
docs = Docx2txtLoader(file_path).load()  # type: ignore
print(docs)
