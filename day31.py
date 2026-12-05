import json
results = {}
skipped = []
from pathlib import Path
import jieba
folder = Path("E:/learn_python")
for p in sorted(folder.glob("*.txt")):
    if p.name =="requirements.txt":
        continue
    try:
        text = p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print("跳过(编码不是utf-8):", p.name)
        skipped.append(p.name)
        continue
    counts = {}
    for word in jieba.lcut(text):
        if len (word) >= 2 and word.strip():
            counts[word] = counts.get(word,0) + 1
    results[p.name] = counts
inv = {}
for fname, counts in results.items():
    for word, n in counts.items():
        inv.setdefault(word, {})[fname] = n
with open("day31_inverted.json", "w", encoding="utf-8") as f:
    json.dump(inv, f, ensure_ascii=False, indent=2)
with open("day31_inverted.json", "r", encoding="utf-8") as f:
    back = json.load(f)
print("成功读取:", len(results),"个文件")
print("跳过:", skipped)
print("一致:", back == inv)
t = Path("E:/learn_python/article_cn.txt").read_text(encoding="utf-8")
print("不同词:", len(inv))
for q in ["检索","RAG","灭霸","向量"]:
    hit = inv.get(q,{})
    print(q, "→", len(hit), "个文件  /", sum(hit.values()),"次 |", list(hit.keys()))
