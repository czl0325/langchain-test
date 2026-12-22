"""
Demo：RAG 文档加载 —— JSONLoader 加载 JSON 文件

【功能】
  演示用 JSONLoader 加载 JSON 数据，并修复中文被转义的问题：
  JSONLoader 内部用 ensure_ascii=True 会把中文转成 \\uXXXX，这里解析后重新序列化还原中文。

【知识点】
  1. JSONLoader：按 jq_schema 从 JSON 中提取文本，jq_schema="." 表示取整个对象
  2. jq 表达式：JSONLoader 底层用 jq 库筛选字段，如 .data、.items[] 等
  3. text_content=False：返回整个 JSON 对象字符串，而非某个文本字段
  4. 中文转义问题：ensure_ascii=True 会把中文变 \\uXXXX，用 json.loads + json.dumps(ensure_ascii=False) 还原
  5. 遍历 Document 修改 page_content：加载后可对文档内容做后处理

【应用】
  JSON 是接口和配置文件常用格式，加载后做清洗（如还原中文）是常见的数据预处理步骤；
  需安装 jq（requirements.txt 中已列）。

【运行前提】
  需在相对路径 assets/hotel.json 准备 JSON 文件；需安装 jq；无需连接模型。
"""

import json

from langchain_community.document_loaders import JSONLoader

file_path = "assets/hotel.json"
json_data = JSONLoader(file_path=file_path, jq_schema=".", text_content=False).load()

# JSONLoader 内部用 ensure_ascii=True 序列化，中文被转义成 \uXXXX；解析回原始对象再重新序列化
for doc in json_data:
    parsed = json.loads(doc.page_content)
    doc.page_content = json.dumps(parsed, ensure_ascii=False, indent=2)

print(json_data)
