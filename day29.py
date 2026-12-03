import json
results = {}
skipped = []
from pathlib import Path
import re
pat = r"[\u4e00-\u9fff]+|[a-zA-Z]+|\d+"
folder = Path("E:/learn_python")
for p in sorted(folder.glob("*.txt")):
    if p.name =="requirements.txt":
        continue
    print(p.name, p.stem, p.suffix)
    try:
        text = p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print("跳过(编码不是utf-8):", p.name)
        skipped.append(p.name)
        continue
    counts = {}
    for word in re.findall(pat, text):
        counts[word] = counts.get(word,0) + 1
    results[p.name] = counts
with open("day29_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
with open("day29_results.json", "r", encoding="utf-8") as f:
    back = json.load(f)
print("成功读取:", len(results),"个文件")
print("跳过:", skipped)
print("一致:", back ==results)
t = Path("E:/learn_python/article_cn.txt").read_text(encoding="utf-8")
print("清洗前 split():", len(t.split()),"块")
print("清洗后 findall:", len(re.findall(pat, t)),"块")