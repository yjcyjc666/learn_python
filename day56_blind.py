import numpy as np
def cosine(a, b):
    da = np.linalg.norm(a)
    db = np.linalg.norm(b)
    if da == 0 or db == 0:
        return 0.0
    return round(float(np.dot(a, b) / (da * db)), 4)
def chunk_by_size(docs, size):
    chunks = []
    for i in range(0, len(docs), size):
        chunks.append(" ".join(docs[i:i + size]))
    return chunks
def main():
    docs = ["a", "b", "c", "d", "e", "f", "g"]
    print(chunk_by_size(docs, 2))
    print(chunk_by_size(docs, 3))
if __name__ == "__main__":
     main()