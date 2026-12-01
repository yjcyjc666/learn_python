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
if __name__ == "__main__":
    s =WordStore("__selftest.json")
    s.add("apple",2)
    s.add("banana",1)
    s.save()
    print(WordStore("__selftest.json").load())