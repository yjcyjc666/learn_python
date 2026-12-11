import json
import numpy as np
def main():
    with open("day36_numpy.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    s1 = np.array(data["分数数组"][0])
    s1 = np.array(data["分数数组"][0])
    s2 = np.array(data["分数数组"][1])
    mat = np.array(data["练习矩阵"])
    b = s2[:4]
    report = {
        "逐元素运算": {"s1乘2": (s1 * 2).tolist(), "s1加1": (s1 + 1).tolist(),
            "s1平方": [round(x, 4) for x in (s1 ** 2).tolist()]},
        "聚合": {"总和": round(float(s1.sum()), 3), "均值": round(float(s1.mean()), 3),
            "最大值": float(s1.max()), "最大值索引": int(s1.argmax())},
        "点积": {"s1点乘s1": round(float(np.dot(s1, s1)), 3),
            "s1点乘s2前4": round(float(np.dot(s1, b)), 3)},
        "余弦相似度": round(float(np.dot(s1, b) / (np.linalg.norm(s1) * np.linalg.norm(b))), 4),
        "矩阵乘对照": {"mat_at_s1": [round(x, 3) for x in (mat @ s1).tolist()],
               "mat_mul_s1_首行": [round(x, 3) for x in (mat * s1)[0].tolist()],
               "广播形状": list((mat * s1).shape)},
        }
    with open("day37_numpy2.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open("day37_numpy2.json", "r", encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == report)
    print("总和:", report["聚合"]["总和"])
if __name__ == "__main__":
    main()



















