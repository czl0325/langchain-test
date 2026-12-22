"""
Demo：@tool 进阶 —— 用 Pydantic Schema 精确定义工具参数（args_schema）

【功能】
  演示用 @tool(args_schema=FieldInfo) 显式指定参数结构，
  为每个参数添加中文描述，并打印工具的名称、参数、描述等元信息。

【知识点】
  1. @tool(args_schema=FieldInfo)：用 Pydantic 模型显式定义工具参数 schema
  2. Field(description=...)：给参数加描述，这些信息会提供给大模型帮助其正确调用
  3. 工具元信息：add_number.name（名称）、.args（参数 schema）、.description（描述）、.return_direct
  4. 对比基础版：基础版靠类型注解推断 schema，本版用 args_schema 精确控制描述
  5. 描述的重要性：清晰的参数描述能显著提升大模型选择并正确调用工具的准确率

【应用】
  给 Agent 的工具写清参数是提示词工程的重要环节，
  args_schema + Field(description) 是生产级工具定义的标准做法。

【运行前提】
  需安装 pydantic，无需连接模型。
"""

from pydantic import BaseModel, Field
from langchain.tools import tool

class FieldInfo(BaseModel):
    a: int = Field(description="第一个整数")
    b: int = Field(description="第二个整数")

@tool(args_schema=FieldInfo)
def add_number(a: int, b: int) -> int:
    """两个整数相加"""
    return a + b

print(add_number.name)
print(add_number.args)
print(add_number.description)
print(add_number.return_direct)


res = add_number.invoke({"a": 1, "b": 2})
print(res)

