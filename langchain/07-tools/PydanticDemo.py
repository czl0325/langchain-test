"""
Demo：Pydantic StrictInt 严格类型校验

【功能】
  演示 Pydantic 中 StrictInt（严格整数）与 BaseModel 的校验行为：
  传入字符串 "22" 给 StrictInt 字段会因类型不严格匹配而触发 ValidationError。

【知识点】
  1. BaseModel：Pydantic 数据模型基类，实例化时自动校验字段类型
  2. StrictInt：严格整数类型，只接受真正的 int，不接受 "22" 这类可转换的字符串
  3. ValidationError：校验失败抛出的异常，用 try/except 捕获打印
  4. 对比普通 int：int 字段会自动把 "22" 转成 22，StrictInt 则拒绝转换
  5. 这是工具（Tool）章节的铺垫：理解参数 schema 背后的类型校验机制

【应用】
  定义工具参数或模型结构化输出时，严格控制类型能避免隐式转换带来的隐患；
  理解宽松类型与严格类型的区别有助于设计出健壮的工具接口。

【运行前提】
  需安装 pydantic，无需连接模型。
"""

from pydantic import BaseModel, StrictInt, ValidationError


class Person(BaseModel):
    name: str
    age: StrictInt

try:
    person = Person(name="John", age="22")
    print(person.name)
    print(person.age)
except ValidationError as e:
    print(e)
