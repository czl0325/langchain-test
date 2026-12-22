"""
Demo：RAG 文档加载 —— CSVLoader 加载 CSV 文件

【功能】
  演示用 CSVLoader 加载 CSV 表格文件，把每一行转成一个 Document 对象。

【知识点】
  1. CSVLoader：把 CSV 每行转成 Document，列内容默认以 "列名: 值" 形式写入 page_content
  2. 表格数据文档化：结构化表格可按行拆解为文档，便于向量检索
  3. 与文本加载器对比：CSV 有列结构，加载时保留字段名信息
  4. load() 返回 Document 列表，每行一条

【应用】
  商品列表、FAQ 表、错误码表等结构化数据常以 CSV 存储，
  用 CSVLoader 转成文档后即可纳入 RAG 知识库实现问答。

【运行前提】
  需在相对路径 assets/有错误的比赛.csv 准备 CSV 文件；无需连接模型。
"""

from langchain_community.document_loaders import CSVLoader

file_path = "assets/有错误的比赛.csv"
csv = CSVLoader(file_path).load()
print(csv)
