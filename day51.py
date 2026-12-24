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
    f = open("day51_corpus.txt","r",encoding = "utf-8")
    docs = f.read ().splitlines()
    f.close ()
    vecs = model.encode(docs)
    q = model.encode("Python 怎么读取文件？")
    ranked = rank_similar(q, dict(zip(docs, vecs)))
    print("语料条数:", len(docs))
    print(ranked[:5])
if __name__ == "__main__":
    main()