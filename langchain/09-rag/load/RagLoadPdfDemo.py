"""
Demo：RAG 文档加载 —— PyPDFLoader 加载 PDF 文件

【功能】
  演示用 PyPDFLoader 加载 PDF 文档为 Document 列表。
  示例中 file_path 留空，需自行填入要加载的 PDF 文件路径。

【知识点】
  1. PyPDFLoader：基于 pypdf 的 PDF 加载器，通常按页拆分为多个 Document
  2. 每个 Document 的 metadata 含 page 页码信息，便于溯源
  3. 与 TextLoader 对比：PDF 需专门解析器提取文本，不能当纯文本读
  4. file_path 为空：这是留给学习者练习的占位，需填入实际 PDF 路径

【应用】
  PDF 是企业知识库最常见的文档格式（手册、报告、论文），
  用 PyPDFLoader 加载后即可进入切分、向量化的 RAG 后续流程。

【运行前提】
  需安装 pypdf；需把 file_path 填为真实存在的 PDF 文件路径；无需连接模型。
"""

from langchain_community.document_loaders import PyPDFLoader

file_path = ""
pdf = PyPDFLoader(file_path).load()
print(pdf)
