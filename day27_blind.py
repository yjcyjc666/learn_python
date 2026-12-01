class WordStore:
    def __init__(self,path):
        self.path = path
        self.data = {}

    def add(self,words,num):
        self.data[words] = num
    def save(self):
        import json
        with open(self.path,"w",encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)
    def load(self):
        import json
        with open(self.path,"r",encoding="utf-8") as f:
            back = json.load(f)
        self.data = back
        return self.data
text = open("day27_blind.txt", encoding="utf-8").read()
words = text.split()
counts = {}
for w in words:
    counts[w] = counts.get(w,0) + 1
store = WordStore("day27_store.json")
for w,n in counts.items():
    store.add(w,n)
store.save()
check = WordStore("day27_store.json")   
back = check.load()
print(back)
print("一致:", back == counts)
