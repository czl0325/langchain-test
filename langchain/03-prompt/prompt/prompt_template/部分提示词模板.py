"""
Demo：部分提示词模板（partial 预填充变量）

【功能】
  演示 partial（部分填充）的三种用法：提前固定模板中的某些变量，
  之后只需传入剩余变量即可，适用于“部分参数固定、部分参数动态”的提示词场景。

【知识点】
  1. from_template(..., partial_variables={...})：创建模板时预置部分变量（如当前时间）
  2. template.partial(...)：对已有模板调用 partial 方法，返回一个新模板并固定某变量
  3. 构造函数 partial_variables={"foo": "hello"}：构造时设置默认值，format 时同名参数可覆盖
  4. format 时的覆盖规则：显式传入的变量值优先于 partial 预设值
  5. 动态默认值：如用 datetime.now() 注入时间，创建时求值一次

【应用】
  固定系统提示词、注入当前日期、预设常用角色等场景非常实用；
  能把“不变部分”预置好，调用时只关心“变化部分”，简化接口。

【运行前提】
  纯模板操作，无需连接模型即可运行。
"""

from langchain_core.prompts import PromptTemplate
from datetime import datetime
import time

template1 = PromptTemplate.from_template(
    "现在的时间是：{time}，请对我的问题给出答案，我的问题是：{question}",
    partial_variables={"time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
)
prompt1 = template1.format(question="今天是几号")
print(prompt1)
time.sleep(2)

template2 = PromptTemplate.from_template("现在的时间是：{time}，请对我的问题给出答案，我的问题是：{question}")
partial2 = template2.partial(time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
prompt2 = partial2.format(question="今天是几号")
print(prompt2)
time.sleep(2)

template3 = PromptTemplate(
    template="{foo} {bar}",
    input_variables=["foo", "bar"],
    partial_variables={"foo": "hello"} # 设置foo的默认值
)
prompt3 = template3.format(foo="li4", bar="world")
print(prompt3)
prompt4 = template3.format(bar="world")
print(prompt4)
