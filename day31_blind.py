class Index:
    def __init__(self,path):
        self.path = path
        self.inv = {}
    def load(self):
        import json
        with open(self.path,"r",encoding="utf-8") as f:
            back = json.load(f)   
            self.inv = back
            return self.inv
    def query(self,word):    
        hit = self.inv.get(word,{})
        return len(hit), sum(hit.values()), list(hit.keys())
if __name__ == "__main__":
    import json
    ind = Index("day30_inverted.json")
    ind.load()
    report = {}
    for q in ["灭霸","检索","RAG","向量"]:
        triple = ind.query(q)
        print(q,"→",triple)
        report[q] = list(triple)
    print("不同词块:", len(ind.inv))
    with open("day31_blind.json", "w",encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open("day31_blind.json", "r",encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == report)
    check = Index("day30_inverted.json")
    check.load()
    print("写回:", check.inv == ind.inv)