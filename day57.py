import numpy as np
from sentence_transformers import SentenceTransformer
import chromadb
def main():
    model = SentenceTransformer("BAAI/bge-small-zh-v1.5")
    f = open("day51_corpus.txt","r",encoding = "utf-8")
    docs = f.read().splitlines()
    f.close()
    vecs = model.encode(docs)
    q = model.encode("Python 怎么读取文件?")
    client = chromadb.Client()
    coll = client.get_or_create_collection("docs", embedding_function=None)
    coll.add(ids=[f"doc{i}" for i in range(len(docs))], documents=docs, embeddings=vecs.tolist())
    print("库里条数:", coll.count())
    res = coll.query(query_embeddings=[q.tolist()], n_results=5)
    for dist, doc in zip(res["distances"][0], res["documents"][0]):
        print(dist,doc)

if __name__ == "__main__":
    main()