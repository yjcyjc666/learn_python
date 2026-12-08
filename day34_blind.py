class Board:
    def __init__ (self,path):
        self.path = path
        self.data = {}
    def load(self):
        import json
        with open(self.path, "r", encoding="utf-8") as f:
            back = json.load(f)
            self.data = back
        return self.data
    def summary(self):
        items = []
        total = 0
        for key, v in self.data.items():
            total += sum(s for f, s in v["排名"])
            items.extend(v["排名"])
        best_f, best_s = "", 0
        for f, s in items:
            if s > best_s:
                best_f, best_s = f, s
        top3 = sorted(items, key=lambda kv:kv[1],reverse=True)[:3]
        return {"查询组数": len(self.data),
                "排名条目总数": len(items),
                "全局总分":total,
                "擂台冠军":best_f,
                "全局top3":top3}
if __name__ == "__main__":
    import json
    Bd = Board("day33_rank.json")
    Bd.load()
    report = Bd.summary()
    with open("day34_blind.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open("day34_blind.json", "r", encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == report)
    print("查询组数:",report["查询组数"],
          "排名条目总数:",report["排名条目总数"],
          "全局总分:",report["全局总分"],
          "擂台冠军:",report["擂台冠军"],
          "全局top3:",report["全局top3"])