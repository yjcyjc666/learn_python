class board:
    def __init__(self,path):
        self.path = path
        self.data = {}
    def load(self):
        import json
        with open(self.path, "r", encoding="utf-8") as f:
            back =json.load(f)
            self.data = back
            return self.data
    def summary(self):
        items = []
        total = 0
        by_files = {}
        for key, v in self.data.items():
            for f, s in v["排名"]:
                items.append([f, s])
                total += s
                by_files[f] = by_files.get(f, 0) + s
        ranked = [[f,round(s,3)] for f, s in
                  sorted(by_files.items(), key=lambda kv:kv[1], reverse=True)] 
        return {"查询组数": len(self.data),
                "条目总数": len(items),
                "全局总分":total,
                "不同文件数":len(by_files),
                "汇总降序表":ranked}
if __name__ == "__main__":
    import json
    bd = board("day34_tfidf.json")
    bd.load()
    report = bd.summary()
    with open("day35_blind.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open("day35_blind.json", "r", encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == report)
    print("查询组数:",report["查询组数"],
          "条目总数:",report["条目总数"],
          "全局总分:",report["全局总分"],
          "不同文件数:",report["不同文件数"],
          "汇总降序表:",report["汇总降序表"])