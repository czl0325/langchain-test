"""
Demo：@tool 装饰器 —— 把普通函数变成 LangChain 工具（最简示例）

【功能】
  演示用 @tool 装饰器把一个普通的加法函数包装成 LangChain 工具，
  并通过 invoke 传入字典参数调用它，是学习“工具（Tool）”概念的最小示例。

【知识点】
  1. @tool 装饰器：自动把函数转换为 StructuredTool，供大模型/智能体调用
  2. 函数文档字符串："""将两个整数相加...""" 会成为工具的 description，供模型理解用途
  3. 类型注解 a: int, b: int：自动生成工具的参数 schema（参数名、类型）
  4. add_number.invoke({"a": 1, "b": 2})：工具需通过 invoke 传入字典调用，而非直接函数调用
  5. 工具三要素：name（名称）、description（描述）、args（参数结构）

【应用】
  工具是 Agent 能“动手做事”的基础（查天气、查数据库、计算等）；
  掌握 @tool 是构建能调用外部能力的智能体的第一步。

【运行前提】
  纯工具演示，无需连接模型。
"""

from langchain.tools import tool

@tool
def add_number(a: int, b: int) -> int:
    """将两个整数相加并返回结果。"""
    return a + b

result = add_number.invoke({"a": 1, "b": 2})
print(result)
