"""
Demo：Annotated 结合 Pydantic Field 做数据校验

【功能】
  演示用 Annotated[int, Field(ge=0, le=150)] 给字段加校验规则，
  当传入非法值（如 age=188）时 Pydantic 抛出 ValidationError，体会强类型校验。

【知识点】
  1. Annotated[int, Field(ge=0, le=150, description=...)]：把 Field 约束附加到类型上
  2. Field(ge=..., le=..., description=...)：定义数值范围与字段说明
  3. BaseModel：Pydantic 数据模型基类，实例化时自动校验
  4. ValidationError：校验失败时抛出的异常，用 try/except 捕获并打印
  5. 对比 AnnotatedTypeDict：TypedDict 不校验，Pydantic 会真正校验

【应用】
  Pydantic 校验能确保模型输出的数据符合预期范围，避免脏数据进入业务系统；
  是结构化输出可靠性保障的关键手段。

【运行前提】
  需安装 pydantic，无需连接模型。
"""

from typing import Annotated
from pydantic import BaseModel, Field, ValidationError

Age = Annotated[int, Field(ge=0, le=150, description="年龄，范围0~150。")]

class Person(BaseModel):
    name: str
    age: Age


try:
    p = Person(name="abc", age=188)
except ValidationError as e:
    print(e)