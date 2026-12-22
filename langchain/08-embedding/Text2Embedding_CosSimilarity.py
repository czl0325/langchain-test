"""
Demo：文本向量化与余弦相似度计算

【功能】
  演示把三段文本转成向量，并两两计算余弦相似度，
  直观展示语义相近的文本（“苹果水果”）相似度高于语义不同的文本（“苹果手机”）。

【知识点】
  1. OllamaEmbeddings：调用本地 Ollama 的嵌入模型（embeddinggemma-2:440m）把文本转向量
  2. embed_documents(texts)：批量把文本列表转成向量列表
  3. 余弦相似度：cos(a,b) = a·b / (|a||b|)，衡量两个向量方向接近程度，取值 [-1,1]
  4. numpy 实现：np.dot 点积、np.linalg.norm 求模长
  5. 语义检索基础：向量相似度是 RAG、语义搜索判断相关性的核心

【应用】
  文本相似度用于语义搜索、去重、聚类、推荐等；
  理解“文本→向量→相似度”是掌握 RAG 检索环节的关键基础。

【运行前提】
  需本机启动 Ollama 并拉取 embeddinggemma-2:440m 嵌入模型；需安装 numpy。
"""

from langchain_ollama import OllamaEmbeddings
import numpy as np

embeddings = OllamaEmbeddings(base_url="http://localhost:11434", model="embeddinggemma-2:440m")
texts = [
    "我喜欢吃苹果",
    "苹果是我最喜欢吃的水果",
    "我喜欢用苹果手机"
]

def cosine_similarity(a: list[float], b: list[float]) -> float:
    """计算余弦相似度"""
    va, vb = np.array(a), np.array(b)
    return float(np.dot(va, vb) / (np.linalg.norm(va) * np.linalg.norm(vb)))

vectors = embeddings.embed_documents(texts)

print(f"{'':>20} | {texts[0]:>12} | {texts[1]:>12} | {texts[2]:>12}")
print("-" * 70)
for i, t in enumerate(texts):
    sims = [cosine_similarity(vectors[i], vectors[j]) for j in range(len(texts))]
    print(f"{t:>16} | {sims[0]:>10.4f} | {sims[1]:>10.4f} | {sims[2]:>10.4f}")

print("\n各对文本的余弦相似度：")
pairs = [(0, 1), (0, 2), (1, 2)]
for i, j in pairs:
    sim = cosine_similarity(vectors[i], vectors[j])
    print(f"  \"{texts[i]}\" vs \"{texts[j]}\" => {sim:.4f}")