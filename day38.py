import json
import numpy as np
def main():
    with open("day36_numpy.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    s1 = np.array(data["分数数组"][0])
    s2 = np.array(data["分数数组"][1])
    mat = np.array(data["练习矩阵"])
    b = s2[:4]
    v = s1[1:3].copy()
    v[0] = 0.0
    report = {
        "Q01": list(s1.shape),
        "Q02": int(mat.ndim),
        "Q03": int(mat.size),
        "Q04": str(s1.dtype),
        "Q05": s1[1:3].tolist(),
        "Q06": s1[::-1].tolist(),
        "Q07": s1[s1 > 5].tolist(),
        "Q08": mat[1].tolist(),
        "Q09": mat[:, 2].tolist(),
        "Q10": round(float(s1[1]), 3),
        "Q11": (s1 * 2).tolist(),
        "Q12": (s1 + 1).tolist(),
        "Q13": [round(x, 4) for x in (s1 ** 2).tolist()],
        "Q14": round(float(s1.sum()), 3),
        "Q15": round(float(s1.mean()), 3),
        "Q16": int(s1.argmax()),
        "Q17": round(float(np.dot(s1, b)), 3),
        "Q18": round(float(np.dot(s1, b) / (np.linalg.norm(s1) * np.linalg.norm(b))), 4),
        "Q19": [round(x, 3) for x in (mat @ s1).tolist()],
        "Q20": list((mat * s1).shape),
    }
    with open("day38_numpy20.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open("day38_numpy20.json", "r", encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == report)
    print("Q01:", report["Q01"], "Q20:", report["Q20"])
if __name__ == "__main__":
    main()