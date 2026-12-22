import numpy as np
from sentence_transformers import SentenceTransformer
def cosine(a,b):
    n = np.linalg.norm(a) * np.linalg.norm(b)
    if n == 0:
        return 0.0
    return np.dot(a, b) / n
model = SentenceTransformer("BAAI/bge-small-zh-v1.5")
v_dog = model.encode("狗")
v_cat = model.encode("猫")
v_fish = model.encode("金鱼")
v_w = model.encode("今天天气不错")
print("狗向量形状:", v_dog.shape)
print("狗vs猫:", cosine(v_dog, v_cat))
print("狗vs金鱼:", cosine(v_dog, v_fish))
print("狗vs今天天气不错:", cosine(v_dog, v_w))