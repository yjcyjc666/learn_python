class board:
    def __init__(self,path):
        self.path = path
        self.data = {}
    def load(self):
        import json
        with open(self.path, "r", encoding="utf-8") as f:
            back = json.load(f)
            self.data = back
            return self.data
    def summary(self):
        arrs = self.data["分数数组"]
        s1 = arrs[0]
        recalc = {
            "s1_中间两个": s1[1:3],
            "s1_反转": s1[::-1],
            "s1_大于5": [x for x in s1 if x > 5],
        }
        table = {k: [v, v == self.data["切片"][k]] for k, v in recalc.items()}
        return{
            "数组组数": len(arrs),
            "各数组元素数": [len(a) for a in arrs],
            "各数组总分": [round(sum(a), 3) for a in arrs],
            "形状校验一致": self.data["形状"][:2] == [[len(a)] for a in arrs],
            "切片复算表": table,
        }
if __name__ == "__main__":
    import json
    bd = board("day36_numpy.json")
    bd.load()
    report = bd.summary()
    with open("day37_blind.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open("day37_blind.json", "r", encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == report)
    print("数组组数:",report["数组组数"],
          "各数组元素数:",report["各数组元素数"],
          "各数组总分:",report["各数组总分"],
          "形状校验一致:",report["形状校验一致"],
          "切片复算表:",report["切片复算表"])