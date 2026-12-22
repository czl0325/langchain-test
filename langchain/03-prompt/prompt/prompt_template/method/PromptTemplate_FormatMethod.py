"""
Demo：PromptTemplate 的 format 方法

【功能】
  演示最基础的 format 方法：把变量填充进模板，直接得到一个渲染后的字符串提示词。

【知识点】
  1. PromptTemplate.from_template：从字符串创建模板，自动识别 {role}、{question} 占位符
  2. template.format(role=..., question=...)：用关键字参数填充，返回 str 字符串
  3. format 的返回类型是纯字符串，适合直接打印或传给接受字符串模型的场景
  4. 与 invoke 的区别：format 直接返回字符串，invoke 返回 PromptValue 对象

【应用】
  format 是最直观的模板渲染方式，适合快速生成提示词文本、调试模板内容；
  是理解“模板变量替换”的入门操作。

【运行前提】
  纯模板操作，无需连接模型即可运行。
"""

from langchain_core.prompts import PromptTemplate

template = PromptTemplate.from_template("你是一个专业的{role}工程师，请回答我的问题，我的问题是：{question}，输出markdown形式。")

prompt = template.format(role="Python", question="快速排序怎么写")
print(prompt)
