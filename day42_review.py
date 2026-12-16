import numpy as np
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
report = {
    "点积": round(float(np.dot(a, b)), 3),
    "余弦相似度": round(float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))), 4),
    }
m = np.array([[1, 2],[3, 4]])
print(report)
print("第1行", m[0])
print("形状", m.shape)
print("元素总数", m.size)