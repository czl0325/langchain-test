"""
Demo：PromptTemplate 的 partial 方法

【功能】
  演示用 partial 方法预先固定模板中的部分变量（如 role），
  得到一个“半成品”模板，之后再 format 剩余变量即可。

【知识点】
  1. template.partial(role="Python")：返回一个新模板，role 已被固定
  2. partial 后 input_variables 减少：被固定的变量不再需要重复传入
  3. partial.format(question=...)：只需填充剩余变量，得到完整提示词
  4. 与创建时 partial_variables 的区别：这里是“对已有模板再加工”，更灵活

【应用】
  适合“同一模板、某个字段几乎所有调用都相同”的场景（如固定角色、固定语言），
  通过预填充简化后续每次调用的入参。

【运行前提】
  纯模板操作，无需连接模型即可运行。
"""

from langchain_core.prompts import PromptTemplate

template = PromptTemplate.from_template("你是一个专业的{role}工程师，请回答我的问题，我的问题是：{question}，输出markdown形式。")

# partial可以格式化部分变量
partial = template.partial(role="Python")
print(partial)
print(type(partial))

prompt = partial.format(question="快速排序怎么写")
print(prompt)
print(type(prompt))
