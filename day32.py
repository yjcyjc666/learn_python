import json
with open("day31_inverted.json","r",encoding="utf-8") as f:
    inv = json.load(f)
queries = [("检索","RAG","AND"),
           ("检索","RAG","OR"),
           ("灭霸","妈妈","AND"),
           ("灭霸","检索","AND")]
report = {}
for w1, w2, mode in queries:
    a = set(inv.get(w1, {}).keys())
    b = set(inv.get(w2, {}).keys())
    hit = sorted(a & b) if mode == "AND" else sorted(a | b)
    total = sum(inv.get(w1, {}).get(f, 0) + inv.get(w2, {}).get(f,0) for f in hit)
    key = f"{w1} {mode} {w2}"
    report[key] = {"文件": hit, "合计次数": total}
    print(key, "→", len(hit), "文件 /", total, "次 |", hit)
with open("day32_search.json", "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)
with open("day32_search.json", "r", encoding="utf-8") as f:   
    back = json.load(f)
print("一致:", back == report)