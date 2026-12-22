"""
Demo：从外部 JSON 文件加载提示词模板

【功能】
  演示把提示词模板定义在外部 prompt.json 文件中，程序读取后用 PromptTemplate 构造，
  实现“提示词与代码分离”，便于非开发人员维护提示词。

【知识点】
  1. 提示词外部化：模板和 input_variables 存放在 JSON，代码只负责加载和填充
  2. json.load：读取 JSON 文件为字典，取出 template 和 input_variables 字段
  3. PromptTemplate(template=..., input_variables=...)：用外部数据构造模板
  4. with open(..., encoding="utf-8")：上下文管理器安全读文件，指定 UTF-8 避免中文乱码

【应用】
  生产环境中提示词常需频繁调整且由产品或运营维护，
  把提示词放到配置文件可做到“改提示词不改代码、不重新发版”。

【运行前提】
  需在脚本同目录准备 prompt.json 文件，包含 template 与 input_variables 字段；
  注意脚本的工作目录需能找到该文件（相对路径）。
"""

import json
from langchain_core.prompts import PromptTemplate

with open("prompt.json", "r", encoding="utf-8") as f:
    data = json.load(f)
template = PromptTemplate(
    template=data["template"],
    input_variables=data["input_variables"],
)
prompt = template.format(name="AI助手", what="搞笑故事")
print(prompt)
print(type(prompt))