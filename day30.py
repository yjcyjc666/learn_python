import json
with open("day29_results.json","r", encoding="utf-8") as f:
    fwd = json.load(f)
inv = {}
for fname, counts in fwd.items():
    for word, n in counts.items():
        inv.setdefault(word, {})[fname] = n
with open("day30_inverted.json", "w", encoding="utf-8") as f:
    json.dump(inv, f, ensure_ascii=False, indent=2)
with open("day30_inverted.json", "r",encoding="utf-8") as f:
    back = json.load(f)
print("不同词块:", len(inv))
print("一致:", back == inv)
for q in ["检索","RAG","灭霸","向量"]:
    hit = inv.get(q,{})
    print(q, "→", len(hit), "个文件  /", sum(hit.values()),"次 |", list(hit.keys()))