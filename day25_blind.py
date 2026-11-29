class WordCountTool:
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
        return num
wct =WordCountTool()
for name in ("day25_blind.txt","no_exist.txt"):
    text = wct.read_file(name)
    if not text:
        print(f"文件{name}不存在，已跳过")
    else:
        print(f"文件{name}已统计,共计{wct.analyze(text)}个词")