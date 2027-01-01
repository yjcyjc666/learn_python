import numpy as np
from sentence_transformers import SentenceTransformer
import chromadb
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
    docs = f.read().splitlines()
    f.close()
    vecs = model.encode(docs)
    q = model.encode("Python 怎么读取文件？")
    client = chromadb.Client()
    topics = ["读文件", "编程入门", "余弦", "embedding", "向量库", "猫", "狗", "天气", "美食", "运动"]
    metas = [{"topic": topics[i // 5]} for i in range(len(docs))]
    coll = client.get_or_create_collection("docs", embedding_function=None)
    coll.add(ids=[f"doc{i}" for i in range(len(docs))], documents=docs, embeddings=vecs.tolist(), metadatas=metas)
    res = coll.query(query_embeddings=[q.tolist()], n_results=5)
    chroma_docs = res["documents"][0]
    numpy_ranked = rank_similar(q, dict(zip(docs, vecs)))[:5]
    numpy_docs = [r[0] for r in numpy_ranked]
    print("一致:", chroma_docs == numpy_docs)
    print(chroma_docs)
    print(numpy_ranked)
    print(1 - res["distances"][0][0] / 2, numpy_ranked[0][1])
    new_text = "文件读完后要记得关闭文件。"
    new_vec = model.encode(new_text)
    coll.update(ids=["doc0"], documents=[new_text], embeddings=[new_vec.tolist()], metadatas=[{"topic": "读文件"}])
    print(coll.get(ids=["doc0"])["documents"], coll.count())
    coll.delete(ids=["doc1"])
    print(coll.count(), coll.get(ids=["doc1"])["ids"])
if __name__ == "__main__":
    main()
