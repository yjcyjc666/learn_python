import numpy as np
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
if __name__ == "__main__":
    q = np.array([1.0,0.0,0.0])
    cands = {"猫": np.array([1.0,0.0,0.0]), "狗": np.array([0.9,0.3,0.0]),
             "金鱼": np.array([0.0,1.0,0.0]), "电脑": np.array([0.0,0.0,1.0])} 
    print(rank_similar(q, cands))