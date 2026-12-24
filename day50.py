import numpy as np
from sentence_transformers import SentenceTransformer
def cosine(a, b):
    da = np.linalg.norm(a)
    db = np.linalg.norm(b)
    if da == 0 or db == 0:
        return 0.0
    return round(float(np.dot(a, b) / (da * db)), 4)
def rank_similar(query, candidates):
    results = []
    for name, v in candidates.items():
        results.append([name, cosine(query, v)])
    results.sort(key=lambda x: x[1], reverse=True)
    return results
def main():
    model = SentenceTransformer("BAAI/bge-small-zh-v1.5")
    docs = ("Python是一种编程语言，语法简洁，适合初学者入门。",
    "向量化是把文本转换成数字向量的过程，是语义检索的基础。",
    "猫咪是常见的宠物，性格独立，喜欢睡觉。",
    "今天天气很好，适合出去散步。",
    "黄金是一种贵金属，具有保值功能。")
    whole = " ".join(docs)
    vecs = model.encode(docs)
    q = model.encode("怎么开始学编程？")
    print("整篇:", cosine(model.encode(whole), q))
    print(rank_similar(q, dict(zip(docs, vecs))))
if __name__ == "__main__":
    main()
