import numpy as np
def cosine(a, b):
    da = np.linalg.norm(a)
    db = np.linalg.norm(b)
    if da == 0 or db == 0:
        return 0.0
    return round(float(np.dot(a, b) / (da * db)), 4)
def pair_all (vecs):
    names = list(vecs)
    results = []
    for i in range(len(names)):
          for j in range(i+1, len(names)):
                w1 = names[i]
                w2 = names[j]
                v1 = vecs[w1]
                v2 = vecs[w2]
                results.append([w1, w2, cosine(v1, v2)])
    return results
def main():
    q = np.array([1.0,0.0,0.0])
    vecs = {"猫": np.array([1.0,1.0,0.0,1.0]), "狗": np.array([1.0,1.0,0.0,1.0]),
             "金鱼": np.array([0.0,0.0,1.0,1.0]), "蛇": np.array([0.0,0.0,1.0,0.0])} 
    print(pair_all(vecs))
if __name__ == "__main__":
     main()