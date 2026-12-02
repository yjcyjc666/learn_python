import json
results = {}
skipped = []
from pathlib import Path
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
    for word in text.split():
        counts[word] = counts.get(word,0) + 1
    results[p.name] = counts
with open("day28_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
with open("day28_results.json", "r", encoding="utf-8") as f:
    back = json.load(f)
print("成功读取:", len(results),"个文件")
print("跳过:", skipped)
print("一致:", back ==results)