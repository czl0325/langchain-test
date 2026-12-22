"""
Demo：组合提示词（用 + 拼接多个模板）

【功能】
  演示用加号 + 把多个 PromptTemplate 拼接成一个新模板：
  既能“模板 + 字符串”，也能“模板 + 模板”，拼接后变量合并，可一次性 format 填充。

【知识点】
  1. PromptTemplate 的 + 运算符：重载了加法，返回一个包含所有占位符的新模板
  2. 模板 + 普通字符串：字符串中的 {占位符} 同样会被识别合并
  3. 模板 + 模板：两个模板的变量集合并集成为新模板的 input_variables
  4. 组合后 format：用一次调用填入所有变量（topic、length 等）

【应用】
  把大型提示词拆成多个可复用片段（如“角色设定 + 任务要求 + 输出格式”）再拼接，
  便于模块化管理和复用提示词，是提示词工程的重要组织方式。

【运行前提】
  纯模板操作即可运行，无需连接模型。
"""

from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama

template1 = PromptTemplate.from_template("请用一句话介绍{topic}，要求通俗易懂。\n") + "内容不超过{length}字。"
prompt1 = template1.format(topic="LangChain", length=100)
print(prompt1)

prompt_a = PromptTemplate.from_template("请用一句话介绍{topic}，要求通俗易懂。\n")
prompt_b = PromptTemplate.from_template("内容不超过{length}字。")
prompt_all = prompt_a + prompt_b
prompt2 = prompt_all.format(topic="LangChain", length=100)
print(prompt2)