"""
Demo：PromptTemplate 的 invoke 方法

【功能】
  演示 invoke 方法及其返回的 PromptValue 对象：
  对比 format 只返回字符串，invoke 返回的对象还能转成字符串或消息列表。

【知识点】
  1. template.invoke({"role":..., "question":...})：传入字典调用，返回 PromptValue 对象
  2. PromptValue：提示词值对象，是 LCEL 链中模板的标准输出形态
  3. prompt.to_string()：把 PromptValue 转成纯字符串（等价于 format 的结果）
  4. prompt.to_messages()：转成消息列表（SystemMessage/HumanMessage 等），供聊天模型使用
  5. LCEL 兼容：invoke 让模板可作为 Runnable 接入管道符 | 组成的链

【应用】
  在 LCEL 链中应优先用 invoke 而非 format，因为链要求组件返回可传递的 Runnable 兼容对象；
  理解 PromptValue 是掌握 LCEL 链式编排的关键。

【运行前提】
  纯模板操作，无需连接模型即可运行。
"""

from langchain_core.prompts import PromptTemplate

template = PromptTemplate.from_template("你是一个专业的{role}工程师，请回答我的问题，我的问题是：{question}，输出markdown形式。")

prompt = template.invoke({"role":"Python", "question":"快速排序怎么写"})
print(prompt)
print(type(prompt))
print(prompt.to_string())
print(type(prompt.to_string()))
print(prompt.to_messages())
print(type(prompt.to_messages()))
