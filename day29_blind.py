import json
from pathlib import Path
class DocScanner:
    def __init__(self,folder): 
        self.index = {}
        self.skipped = []
        self.folder = Path(folder)
    def scan(self):
        for p in sorted(self.folder.glob("*.txt")):
            if p.name == "requirements.txt":
                continue
            print(p.name, p.stem, p.suffix)
            try:
                self.text = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                print("跳过(编码不是utf-8)",p.name)
                self.skipped.append(p.name)
                continue
            self.counts = {}
            lines = self.text.splitlines()
            self.index[p.name] = {"行数":len(lines),"首行":lines[0] if lines else ""}
    def save(self):
        with open("day29_book.json","w",encoding="utf-8") as f:
            json.dump(self.index, f, ensure_ascii=False, indent=2)
    def load(self):
        with open("day29_book.json","r",encoding="utf-8") as f:
            back = json.load(f)
            self.index = back
            return self.index

if __name__ == "__main__":
    ds = DocScanner("E:/learn_python")
    ds.scan()
    ds.save()
    check = DocScanner("E:/learn_python")
    back = check.load()
    print("成功读取:", len(back),"个文件")
    print("跳过:", ds.skipped)
    print("一致:", back == ds.index)           