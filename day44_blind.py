import numpy as np
def cosine(a, b):
    return round(float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))), 4)
print(cosine(np.array([1.0, 0.0]), np.array([1.0, 0.0])))
print(cosine(np.array([1.0, 0.0]), np.array([0.0, 1.0])))
print(cosine(np.array([1.0, 0.0]), np.array([-1.0, 0.0])))
