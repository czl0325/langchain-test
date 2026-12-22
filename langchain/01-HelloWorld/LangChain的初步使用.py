"""
Demo：LangChain 的初步使用（HelloWorld）

【功能】
  演示 LangChain 最简调用流程：加载 .env 环境变量 → 用 init_chat_model 初始化一个
  兼容 OpenAI 接口的第三方大模型（智谱 GLM）→ 调用 invoke 提问并打印结果。
  这是学习 LangChain 的第一个入门示例。

【知识点】
  1. load_dotenv：从 .env 文件读取密钥等配置，避免把 API Key 硬编码在代码里
  2. init_chat_model：LangChain 提供的通用模型初始化工厂，通过 model_provider 指定接口协议
  3. model + model_provider：模型名 + 提供方（这里用 openai 协议对接智谱的兼容端点）
  4. os.getenv：读取环境变量中的密钥，配合 dotenv 实现安全配置
  5. base_url：自定义模型服务端点，对接非 OpenAI 官方但兼容其协议的模型
  6. llm.invoke(字符串)：最简单的同步调用方式，传入字符串直接得到 AIMessage 响应

【应用】
  掌握「配置密钥 → 初始化模型 → 发起调用」这三步，是使用任何 LangChain 模型的前提。

【运行前提】
  需安装 python-dotenv、langchain-openai；需在项目目录准备 .env 文件并写入 ZP_APIKEY；
  需有智谱开放平台（open.bigmodel.cn）的 API Key 与可用额度。
"""

import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model


load_dotenv(encoding="utf-8")
llm = init_chat_model(
    model="glm-4.7",
    model_provider="openai",
    api_key=os.getenv("ZP_APIKEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4",
)
res = llm.invoke("你是谁？")
print(res)