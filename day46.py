import numpy as np
def normalize(v):
    n = np.linalg.norm(v)
    if n == 0:
        return v
    return v / n
a = np.array([10.0, 0.0, 0.0])
b = np.array([1.0, 0.0, 0.0])
print(round(float(np.dot(a, b)), 3))
print(round(float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))), 4))
na = normalize(a)
nb = normalize(b)
print(round(float(np.dot(na, nb)), 4))
query = np.array([1.0, 0.0])
doc1 = np.array([3.0, 4.0])
doc2 = np.array([0.0, 1.0])
doc3 = np.array([3, 100.0])
print(round(float(np.dot(query, doc1)), 3))
print(round(float(np.dot(query, doc1) / (np.linalg.norm(query) * np.linalg.norm(doc1))), 4))
print(round(float(np.dot(query, doc2)), 3))
print(round(float(np.dot(query, doc2) / (np.linalg.norm(query) * np.linalg.norm(doc2))), 4))
print(round(float(np.dot(query, doc3)), 3))
print(round(float(np.dot(query, doc3) / (np.linalg.norm(query) * np.linalg.norm(doc3))), 4))
print("doc1 点积/余弦:", round(float(np.dot(query, doc1)),3), round(float(np.dot(query,doc1)/(np.linalg.norm(query)*np.linalg.norm(doc1))),4))
print("doc3 点积/余弦:", round(float(np.dot(query, doc3)),3), round(float(np.dot(query,doc3)/(np.linalg.norm(query)*np.linalg.norm(doc3))),4))