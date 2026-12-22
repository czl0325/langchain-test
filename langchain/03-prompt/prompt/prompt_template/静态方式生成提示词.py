"""
Demo：用静态方式（from_template）生成提示词模板

【功能】
  演示用 PromptTemplate.from_template 快捷方法创建模板：只需传入含占位符的字符串，
  LangChain 自动推断变量名，比构造方法更简洁，是实际开发中最常用的方式。

【知识点】
  1. PromptTemplate.from_template(...)：类方法，自动从 {占位符} 推断 input_variables
  2. 对比构造方法：from_template 无需手写 input_variables，代码更简洁
  3. template.format(...)：填充变量生成最终提示词字符串
  4. 占位符语法：{role}、{question} 会被 format 的关键字参数替换

【应用】
  日常开发中优先用 from_template 创建简单模板，减少样板代码；
  是与上一个 demo（构造方法）配套对比学习的示例。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama


template = PromptTemplate.from_template("你是一个专业的{role}工程师，请回答我的问题，我的问题是：{question}，输出markdown形式。")

prompt = template.format(role="Python", question="快速排序怎么写")
print(prompt)

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
res = model.invoke(prompt)
print(res.content)



