import json
import re
from pathlib import Path
def clean(text):
    import re
    pat = r"[\u4e00-\u9fff]+|[a-zA-Z]+|\d+"
    return re.findall(pat, text)
def count(words):
    counts = {}
    for word in words:
        counts[word] = counts.get(word,0) + 1
    return counts
def top_word(counts):
    best_word = "" 
    best_num =  0
    for word, num in counts.items():
        if num>best_num:
            best_word = word
            best_num = num
    return best_word, best_num
if __name__ == "__main__":
    text = Path("day30_blind.txt").read_text(encoding="utf-8")
    words = clean(text)
    counts = count(words)
    word, num = top_word(counts)
    print("词块数:",len(words))
    print("不同次词数:", len(counts))
    print("最多词数:", word, num, "次")
    with open("day30_book.json", "w",encoding="utf-8") as f:
        json.dump(counts, f, ensure_ascii=False, indent=2)
    with open("day30_book.json", "r",encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == counts)