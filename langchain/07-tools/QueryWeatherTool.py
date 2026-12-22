"""
Demo：定义一个调用真实天气 API 的工具（get_weather）

【功能】
  演示把 OpenWeatherMap 天气查询封装成一个 @tool 工具：
  内置中文城市名到英文名的映射，用 httpx 请求 API，密钥从环境变量读取。
  文件末尾的直接调用示例已被注释，主要用于被其他 demo（如 LLMQueryWeatherDemo）导入。

【知识点】
  1. @tool 定义工具：函数文档字符串作为工具描述，供模型理解
  2. CITY_NAME_MAP：中文城市名 → 英文名的映射，解决模型传中文城市时 API 不识别的问题
  3. httpx.get(url, params=..., timeout=60)：带超时参数的 HTTP 请求（避免无限等待）
  4. os.getenv("WEATHER_APIKEY")：密钥从环境变量读取，不硬编码
  5. load_dotenv：加载 .env 配置文件
  6. units="metric"（公制单位）、lang="zh-cn"（中文描述）：API 参数配置

【应用】
  这是“把外部 API 包装成工具”的典型范例，是 Agent 获取实时数据（天气、股价等）的基础。

【运行前提】
  需安装 httpx、python-dotenv；需在 .env 中配置 WEATHER_APIKEY（到 openweathermap.org 申请）。
"""

import httpx
import json
import os
from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv(encoding="utf-8")

CITY_NAME_MAP = {
    "北京": "Beijing", "上海": "Shanghai", "广州": "Guangzhou",
    "深圳": "Shenzhen", "杭州": "Hangzhou", "成都": "Chengdu",
    "武汉": "Wuhan", "南京": "Nanjing", "重庆": "Chongqing",
    "西安": "Xi'an", "天津": "Tianjin", "苏州": "Suzhou",
    "长沙": "Changsha", "郑州": "Zhengzhou", "青岛": "Qingdao",
    "大连": "Dalian", "厦门": "Xiamen", "昆明": "Kunming",
    "哈尔滨": "Harbin", "沈阳": "Shenyang",
}

@tool
def get_weather(loc):
    """获取天气，loc 为城市名称（中文或英文均可）"""
    loc = CITY_NAME_MAP.get(loc, loc)
    url = "https://api.openweathermap.org/data/2.5/weather"
    query = {
        "q": loc,
        "appid": os.getenv("WEATHER_APIKEY"),
        "units": "metric",
        "lang": "zh-cn",
    }
    response = httpx.get(url, params=query, timeout=60)
    print(f"返回数据：{response}")
    data = response.json()
    return data



# result = get_weather.invoke({"loc": "beijing"})
# print(result)