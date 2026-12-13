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
        keys = list(d.keys())
        nums = [(k, v) for k, v in d.items()
                if isinstance(v,(int, float)) and not isinstance(v,bool)]
        num_keys = [k for k, v in nums]
        total = round(sum(v for k, v in nums), 3)
        best = None
        for k, v in nums:
            if best is None or v > best[1]:
                best = [k,v]
        return{"题目数": len(keys),
               "数值题": num_keys,
               "数值总和": total,
               "最高题": best}
if __name__ == "__main__":
    import json
    bd = board("day38_numpy20.json")
    bd.load()
    report = bd.summary()
    with open("day39_blind.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open("day39_blind.json", "r", encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == report)
    print("题目数:",report["题目数"],
          "数值题:",report["数值题"],
          "数值总和:",report["数值总和"],
          "最高题:",report["最高题"])