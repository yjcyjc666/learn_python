import numpy as np
def normalize(v):
    n = np.linalg.norm(v)
    if n == 0:
        return v
    return v / n
a = np.array([3.0, 4.0])
b = np.array([-3.0, -4.0])
c = np.array([1.0, 0.0])
d = np.array([0.0, 1.0])
print("[3,4]vs[3,4]:",round(float(np.dot(a, a) / (np.linalg.norm(a) * np.linalg.norm(a))), 4))
print("[3,4]vs[-3,-4]:",round(float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))), 4))
print("[1,0]vs[0,1]:",round(float(np.dot(c, d) / (np.linalg.norm(c) * np.linalg.norm(d))), 4))