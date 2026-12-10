class Board:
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
        champs = []
        avgs = []
        fsets = []
        for key, v in self.data.items():
            rows = v["排名"]
            best_f, best_s = "", 0
            for f, s in rows:
                if s > best_s:
                    best_f, best_s = f, s
            champs.append([key, best_f, best_s])
            avgs.append([key, round(sum(s for f, s in rows) / len(rows),3)])
            fsets.append(set(f for f, s in rows))
        same = champs[0][1] == champs[1][1]
        only2 = sorted(fsets[1] - fsets[0])
        return {"查询组数": len(self.data),
                "组内冠军表": champs,
                "冠军是否相同": same,
                "每组平均分":avgs,
                "仅第二组命中":only2}
if __name__ == "__main__":
    import json
    bd = Board("day35_bm25.json")
    bd.load()
    report = bd.summary()
    with open("day36_blind.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open("day36_blind.json", "r", encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == report)
    print("查询组数:",report["查询组数"],
          "组内冠军表:",report["组内冠军表"],
          "冠军是否相同:",report["冠军是否相同"],
          "每组平均分:",report["每组平均分"],
          "仅第二组命中:",report["仅第二组命中"])