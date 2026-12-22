"""
Demo：用 from_messages 创建 ChatPromptTemplate

【功能】
  演示用 ChatPromptTemplate.from_messages 快捷方法创建聊天模板，
  并对比三种渲染方式：format_messages、invoke、format。

【知识点】
  1. ChatPromptTemplate.from_messages([...])：从消息元组列表创建聊天模板（最常用）
  2. format_messages(...)：返回消息对象列表（SystemMessage/HumanMessage...）
  3. invoke({...})：返回 ChatPromptValue 对象，LCEL 链中推荐使用
  4. format(...)：返回格式化后的字符串（把角色也拼进文本）
  5. 三种方式返回类型不同，适用于不同场景（调试 / 链式调用 / 纯文本）

【应用】
  掌握 from_messages 是构建聊天提示词的基本功；
  理解 invoke 返回 PromptValue 而非字符串，有助于顺利接入 LCEL 链。

【运行前提】
  纯模板操作，无需连接模型即可运行。
"""

from langchain_core.prompts import ChatPromptTemplate

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个{role}，请回答我提出的问题"),
    ("human", "请回答：{question}")
])

prompt1 = chat_prompt.format_messages(**{"role":"python开发工程师", "question":"堆排序怎么写"})
print(prompt1)
print()
prompt2 = chat_prompt.invoke({"role":"python开发工程师", "question":"堆排序怎么写"})
print(prompt2)
print()
prompt3 = chat_prompt.format(**{"role":"python开发工程师", "question":"堆排序怎么写"})
print(prompt3)
print()
