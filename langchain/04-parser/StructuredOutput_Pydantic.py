"""
Demo：PydanticOutputParser + 字段校验实现结构化输出

【功能】
  演示用 Pydantic 模型 Product 定义输出结构（含字段描述和自定义校验），
  通过 PydanticOutputParser 生成格式指令注入提示词，让模型输出合法的 JSON 产品数据。

【知识点】
  1. PydanticOutputParser(pydantic_object=Product)：基于 Pydantic 模型解析输出
  2. Field(description=...)：字段说明，会被写入格式指令帮助模型理解每个字段
  3. field_validator("description")：自定义校验器，如要求简介不少于 10 字
  4. get_format_instructions()：生成格式说明文本，注入 {format_instructions} 占位符
  5. 校验闭环：模型输出 → 解析器校验 → 不合法则抛错，保证数据质量

【应用】
  当结构化输出有业务规则约束（长度、范围、格式）时，
  PydanticOutputParser + validator 能在解析阶段自动拦截不合规数据，健壮性更强。

【运行前提】
  需本机启动 Ollama 并拉取 qwen3:8b 模型；需安装 pydantic。
"""

from typing import TypedDict, Annotated
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field, field_validator

"""
格式化输出模型的结果
"""
class Product(BaseModel):
    name: str = Field(description="产品名称")
    category: str = Field(description="产品类别")
    description: str = Field(description="产品简介")

    @field_validator("description")
    def validate_description(cls, value):
        if len(value) < 10:
            raise ValueError("产品简介字数不少于10字。")
        return value


parser = PydanticOutputParser(pydantic_object=Product)
format_instructions = parser.get_format_instructions()
# 创建聊天提示模板，定义系统角色和用户输入格
chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个AI助手，你只能输出结构化JSON数据。"),
    ("human", "请生成一个关于{topic}的新闻. {format_instructions}")
])
# 格式化提示词，填入具体主题和格式化指令
prompt = chat_prompt.format_messages(topic="小米su7跑车", format_instructions=format_instructions)
print(prompt)
model = ChatOllama(base_url="http://localhost:11434", model="qwen3:8b", reasoning=False)
result = model.invoke(prompt)
print(result)
