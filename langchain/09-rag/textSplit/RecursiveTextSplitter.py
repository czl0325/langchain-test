"""
Demo：递归字符切分器 —— 对纯文本切分（split_text）

【功能】
  演示用 RecursiveCharacterTextSplitter 把一段长文本切成小块（chunk），
  设置每块 100 字符、重叠 30 字符，并打印每块大小与内容。

【知识点】
  1. RAG 切分步骤：文档太长需切成小块，才能向量化并精准检索
  2. RecursiveCharacterTextSplitter：按分隔符递归切分，尽量保持语义完整（默认分隔符：段落→换行→句子→空格→字符）
  3. chunk_size=100：每块最大字符数
  4. chunk_overlap=30：相邻块重叠 30 字符，避免切断点丢失上下文
  5. length_function=len：用字符数衡量长度（中文场景常用）
  6. split_text(content)：切分纯字符串；create_documents：切分并包装成 Document

【应用】
  切分是 RAG 效果的关键：块太大检索不精准、太小上下文不足；
  重叠能缓解语义被切断的问题，是调优 RAG 的核心参数。

【运行前提】
  需安装 langchain-text-splitters，无需连接模型。
"""

from langchain_text_splitters import RecursiveCharacterTextSplitter

content = ("大模型RAG(检索增强生成)是一种结合生成模型与外部知识检索的技术，通过从大规模文档或数据库中检索相关信息，"
           "辅助生成模型以提升回答的准确性和相关性。其核心流程包括用户输入查询、系统检索相关知识、"
           "生成模型基于检索结果生成内容，并输出最终答案。RAG的优势在于能够弥补生成模型的知识盲区"
           "提供更准确、实时和可解释的输出，广泛应用于问答系统、内容生成、客服、教育和企业领域。"
           "然而，其也面临依赖高质量知识库、可能的响应延迟、较高的维护成本以及数据隐私等挑战。")
text_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=30, length_function=len)
splitter_text = text_splitter.split_text(content)
splitter_documents = text_splitter.create_documents(splitter_text)
print(f"原始文件大小：{len(content)}")
print(f"分割文档数量：{len(splitter_documents)}")
for document in splitter_documents:
    print(f"文档片段大小：{len(document.page_content)}，文档内容：{document.page_content}")
