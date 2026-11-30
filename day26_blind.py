class WordBatch:
    def __init__(self):
        self.success = 0
    def read_file(self,name):
        try:
            f = open(name,"r",encoding="utf-8")
            text = f.read()
            f.close()
            text = text.replace(","," ").replace("."," ")
            return text
        except FileNotFoundError:
            return ""
    def split_words(self,text):
        words = text.split()
        return words
    def words_count(self,words):
        num = len(words)
        return num
    def analyze(self,text):
        words = self.split_words(text)
        num = self.words_count(words)
        self.success += 1
        return num
wb = WordBatch()
for name in("day26_blind.txt","no_exist.txt"):
    text = wb.read_file(name)
    if not text:
        print(f"文件{name}不存在,已跳过")
    else:
        print(f"文件{name}共计{wb.analyze(text)}个词")
print(f"本次成功分析{wb.success}个文件")