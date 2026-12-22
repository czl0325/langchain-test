"""
Demo：RAG 文档加载 —— 用 TextLoader 加载 Markdown 文件

【功能】
  演示用 TextLoader 加载 .md（Markdown）文件。
  Markdown 本质是纯文本，因此可直接用 TextLoader 读取，无需专门 Loader。

【知识点】
  1. TextLoader 也适用于 Markdown：md 文件是纯文本，指定 utf-8 编码即可
  2. encoding="utf-8"：显式指定编码，避免中文乱码
  3. 对比：若要保留 Markdown 结构（标题、代码块），可用 UnstructuredMarkdownLoader
  4. load() 返回 Document 列表

【应用】
  技术文档、README、博客多以 Markdown 存储，是构建技术类知识库的常见数据源；
  本例说明“简单格式用通用 Loader 即可”的判断思路。

【运行前提】
  需在相对路径 assets/langchain-redis.md 准备 Markdown 文件；无需连接模型。
"""

from langchain_community.document_loaders import TextLoader

file_path = "assets/langchain-redis.md"
docs = TextLoader(file_path, encoding="utf-8").load()
print(docs)
