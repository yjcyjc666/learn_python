class board:
    def __init__ (self,path):
        self.path = path
        self.data = {}
    def load (self):
        import json
        with open(self.path, "r", encoding="utf-8") as f:
            back = json.load(f)
            self.data = back
            return self.data
    def summary(self):
        d = self.data
        s1 = [round(x - 1, 3) for x in d["逐元素运算"]["s1加1"]]
        c2 = [round(x * 2, 3) for x in s1]
        tot = round(sum(s1), 3)
        mx = max(s1)
        table = {
        "s1乘2": [c2, c2 == d["逐元素运算"]["s1乘2"]],
        "总和": [tot, tot == d["聚合"]["总和"]],
        "最大值": [mx, mx == d["聚合"]["最大值"]],
        }
        return {"键清单": list(d.keys()),
                "s1还原": s1,
                "复算表": table, 
                "条目数": len(table)}
if __name__ == "__main__":
    import json
    bd = board("day37_numpy2.json")
    bd.load()
    report = bd.summary()
    with open("day38_blind.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open("day38_blind.json", "r", encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == report)
    print("键清单:",report["键清单"],
          "s1还原:",report["s1还原"],
          "复算表:",report["复算表"],
          "条目数:",report["条目数"])