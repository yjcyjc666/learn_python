class FileView:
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
        all_files = set()
        total = 0
        hit_count = {} 
        for key, v in self.data.items():
            total += v["合计次数"]
            for f in v["文件"]:
                all_files.add(f)
                hit_count[f] = hit_count.get(f,0) + 1
        best_file = ""
        best_num = 0
        for f in sorted(all_files):
            if hit_count[f] > best_num:
                best_file, best_num = f, hit_count[f]
        return{"查询组数": len(self.data),
               "不同文件数": len(all_files),
               "总合计次数": total,
               "最热文件": best_file,
               "最热命中组数": best_num}
if __name__ == "__main__":
    import json
    fv = FileView("day32_search.json")
    fv.load()
    report = fv.summary()   
    with open("day33_blind.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open("day33_blind.json", "r", encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == report)
    print("查询组数:",report["查询组数"],
          "不同文件数:",report["不同文件数"],
          "总合计次数:",report["总合计次数"],
          "最热文件:",report["最热文件"],
          "最热命中组数:",report["最热命中组数"])