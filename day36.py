import json
import numpy as np
def main():
    with open("day35_bm25.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    groups = list(data.values())
    s1 = np.array([s for f, s in groups[0]["排名"]])
    s2 = np.array([s for f, s in groups[1]["排名"]])
    mat = np.arange(12).reshape(3, 4)
    report = {
        "分数数组": [s1.tolist(), s2.tolist()],
        "形状": [list(s1.shape), list(s2.shape), list(mat.shape)],
        "切片":{
            "s1_中间两个": s1[1:3].tolist(),
            "s1_反转": s1[::-1].tolist(),
            "s1_大于5": s1[s1 > 5].tolist(),
            "mat_0行1列": int(mat[0,1]),
            "mat_第1列": mat[:, 1].tolist(),
            "mat_左下2x2": mat[1:3, 0:2].tolist(),
        },
        "练习矩阵": mat.tolist(),
        "视图验证": {},
    }   
    a = s1.copy(); v = a[:2]; v+= 1
    b = s1.copy(); c = b[:2].copy(); c += 1
    report["视图验证"] = {
        "改视图后前两个": a[:2].tolist(),
        "改copy后前两个": b[:2].tolist(),
    }
    with open("day36_numpy.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open("day36_numpy.json", "r", encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == report)
    print("分数数组:", report["分数数组"], "形状:", report["形状"])
    print("切片:", report["切片"], "视图验证:", report["视图验证"])
if __name__ == "__main__":
    main()