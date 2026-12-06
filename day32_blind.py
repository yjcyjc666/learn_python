class Reporter:
    def __init__(self,path):
        self.path = path
        self.inv = {}
    def load(self):
        import json
        with open(self.path,"r",encoding="utf-8") as f:
            back = json.load(f)
            self.inv = back
            return self.inv
    def summary(self):    
        total = 0
        best_word = "" 
        best_num =  0
        for word, hit in self.inv.items():
            total += sum(hit.values())
            n = len(hit)
            if n > best_num:
                best_word = word
                best_num = n
        return {"词数":len(self.inv),
                "总词数":total,
                "最热词":best_word,
                "最热文件数":best_num}
if __name__ == "__main__":
    import json
    rep = Reporter("day31_inverted.json")
    rep.load()
    report = rep.summary()   
    with open("day32_blind.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open("day32_blind.json", "r", encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == report)
    print("词数:",report["词数"],
          "总词数:",report["总词数"],
          "最热词:",report["最热词"],
          "最热文件数:",report["最热文件数"])