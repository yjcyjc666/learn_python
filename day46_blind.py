import numpy as np
def normalize(v):
    n = np.linalg.norm(v)
    if n == 0:
        return v
    return v / n
print(normalize(np.array([3.0, 4.0])))
print(normalize(np.array([0.0, 0.0, 5.0])))
print(normalize(np.array([1.0, 1.0, 1.0, 1.0])))
  