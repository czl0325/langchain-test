"""
Demo：从外部 YAML 文件加载提示词模板

【功能】
  演示用 LangChain 提供的 load_prompt 直接从 prompt.yaml 文件加载模板，
  比手动解析 JSON 更简洁，是官方推荐的提示词外部化方式。

【知识点】
  1. load_prompt("prompt.yaml", encoding="utf-8")：从 YAML 文件加载提示词模板的便捷函数
  2. YAML 配置：模板类型、template、input_variables 等在 YAML 中声明
  3. warnings.filterwarnings("ignore")：忽略加载过程的告警，让输出更干净
  4. 对比 JSON 手写版：load_prompt 自动识别配置，代码量更少

【应用】
  与 JSON 方式一样实现提示词与代码解耦，YAML 可读性更好、更常用于配置管理；
  是管理大量提示词模板的推荐实践。

【运行前提】
  需在脚本同目录准备 prompt.yaml 文件，且格式符合 LangChain 提示词配置规范；
  注意脚本工作目录需能找到该文件。
"""

from langchain_core.prompts import load_prompt
import warnings
warnings.filterwarnings("ignore")

template = load_prompt("prompt.yaml", encoding="utf-8")
prompt = template.format(name="AI助手", what="滑稽")
print(prompt)
print(type(prompt))