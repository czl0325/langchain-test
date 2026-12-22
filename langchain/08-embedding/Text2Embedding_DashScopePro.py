"""
Demo：多模态嵌入（文本 + 图像向量化）与跨模态相似度

【功能】
  演示绕过 LangChain 封装、直接用 httpx 调用 Ollama 的 /api/embed 接口：
  分别对文本和图像（cat.jpg）向量化，再计算文本与图像的余弦相似度，探索跨模态检索。

【知识点】
  1. Ollama /api/embed 接口：POST 请求，json 中传 model + input（文本）或 images（图片）
  2. embed_text：文本向量化，从响应 embeddings[0] 取向量
  3. embed_image：读取图片为字节 → base64 编码 → 作为 images 参数传入（多模态嵌入）
  4. base64.b64encode：把二进制图片转成可放 JSON 的字符串
  5. Path.read_bytes()：pathlib 读取文件字节
  6. 跨模态相似度：文本向量与图像向量在同一空间，可算相似度（图文检索的基础）
  7. 对比封装版：这里直接用 HTTP API，理解 LangChain Embeddings 类底层做了什么

【应用】
  以图搜图、以文搜图等多模态检索场景；
  直接用 REST API 也适合 LangChain 尚未封装的能力或自定义模型服务。

【运行前提】
  需本机启动 Ollama 并拉取 embeddinggemma-2:440m（需支持图像输入）；
  需安装 httpx、numpy；需在同目录准备 cat.jpg 图片文件。
"""

import base64
import httpx
import numpy as np
from pathlib import Path

OLLAMA_URL = "http://localhost:11434"
MODEL = "embeddinggemma-2:440m"


def embed_text(text: str) -> list[float]:
    """文本向量化"""
    res = httpx.post(f"{OLLAMA_URL}/api/embed", json={
        "model": MODEL,
        "input": text,
    }, timeout=30)
    return res.json()["embeddings"][0]


def embed_image(image_path: str) -> list[float]:
    """图像向量化"""
    img_data = Path(image_path).read_bytes()
    img_b64 = base64.b64encode(img_data).decode()
    res = httpx.post(f"{OLLAMA_URL}/api/embed", json={
        "model": MODEL,
        "images": [img_b64],
    }, timeout=30)
    return res.json()["embeddings"][0]


def cosine_similarity(a: list[float], b: list[float]) -> float:
    """计算余弦相似度"""
    va, vb = np.array(a), np.array(b)
    return float(np.dot(va, vb) / (np.linalg.norm(va) * np.linalg.norm(vb)))


# 文本向量化
text_vec = embed_text("一只猫在沙发上睡觉")
print(f"文本向量维度: {len(text_vec)}")

# 图像向量化（需要准备一张图片）
image_vec = embed_image("cat.jpg")
print(f"图像向量维度: {len(image_vec)}")

# 计算文本与图像的相似度
sim = cosine_similarity(text_vec, image_vec)
print(f"文本与图像的相似度: {sim:.4f}")
