import numpy as np
from sentence_transformers import SentenceTransformer
import chromadb
def main():
    model = SentenceTransformer("BAAI/bge-small-zh-v1.5")
    f = open("day51_corpus.txt","r",encoding = "utf-8")
    docs = f.read().splitlines()
    f.close()
    vecs = model.encode(docs)
    q = model.encode("出门要注意什么")
    client = chromadb.PersistentClient(path="chroma_db")
    topics = ["读文件", "编程入门", "余弦", "embedding", "向量库", "猫", "狗", "天气", "美食", "运动"]
    metas = [{"topic": topics[i // 5]} for i in range(len(docs))]
    coll = client.get_or_create_collection("docs", embedding_function=None)
    if coll.count() == 0:
        coll.add(ids=[f"doc{i}" for i in range(len(docs))], documents=docs, embeddings=vecs.tolist(), metadatas=metas)
        print("写入完成，库里条数:", coll.count())
    else:
        print("库里已有数据:", coll.count(), "条，不再重复写入")
    res = coll.query(query_embeddings=[q.tolist()], n_results=5)
    for dist, topic, doc in zip(res["distances"][0], res["metadatas"][0], res["documents"][0]):
        print(dist, topic, doc)
    res = coll.query(query_embeddings=[q.tolist()], n_results=5, where={"topic": "狗"})
    for dist, topic, doc in zip(res["distances"][0], res["metadatas"][0], res["documents"][0]):
        print(dist, topic, doc)
if __name__ == "__main__":
    main()