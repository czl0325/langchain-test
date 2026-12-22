"""
Demo：用构造方法生成提示词模板（PromptTemplate 构造器）

【功能】
  演示用 PromptTemplate 的构造函数显式创建模板：传入 template 字符串和 input_variables 列表，
  再用 format 填入变量生成最终提示词，最后交给模型调用。

【知识点】
  1. PromptTemplate(template=..., input_variables=[...])：通过构造函数创建模板
  2. template：含 {占位符} 的提示词文本
  3. input_variables：显式声明模板中所有变量名，必须与占位符一一对应
  4. template.format(role=..., question=...)：用关键字参数填充变量，得到最终字符串
  5. 与 from_template 的区别：构造方法需手写 input_variables，from_template 会自动推断

【应用】
  理解“模板 + 变量 = 提示词”的核心思路，是把提示词从硬编码字符串中解耦、
  实现可复用提示词工程的基础。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型。
"""

from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama


template = PromptTemplate(
    template="你是一个专业的{role}工程师，请回答我的问题，我的问题是：{question}，输出markdown形式。",
    input_variables=["role", "question"]
)

prompt = template.format(role="Python", question="冒泡排序怎么写")
print(prompt)

model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
res = model.invoke(prompt)
print(res.content)



