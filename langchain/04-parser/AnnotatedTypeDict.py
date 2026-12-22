"""
Demo：typing.Annotated 与 TypedDict 基础（类型元数据）

【功能】
  演示 Python typing 的 Annotated 和 TypedDict 用法：
  给类型附加额外元数据（如字段说明），为后续结构化输出做铺垫。

【知识点】
  1. Annotated[int, "说明"]：给 int 类型附加任意元数据，不改变类型本身
  2. TypedDict：定义字典的“结构类型”，规定有哪些键、各键的类型
  3. 元数据用途：LangChain 可读取 Annotated 中的描述生成 JSON Schema
  4. 注意：本例用普通 TypedDict，不会运行时校验（age="11"、age2=188 也能构造），
     仅作类型标注；真正的校验需用 Pydantic（见 AnnotatedPyantic.py）

【应用】
  Annotated + TypedDict 是 LangChain .with_structured_output 定义输出结构的两种方式之一；
  理解它有助于掌握“用类型声明驱动模型结构化输出”。

【运行前提】
  纯 Python 类型演示，无需连接模型、无需额外依赖。
"""

from typing import Annotated, TypedDict

Age = Annotated[int, "年龄，范围0~150"]

class Person(TypedDict):
    name: str
    age: int
    age2: Age


p = Person(name="abc", age="11", age2=188)
print(p)