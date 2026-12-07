import json
with open("day31_inverted.json","r",encoding="utf-8") as f:
    inv = json.load(f)
queries = [["检索","RAG"],
           ["检索","RAG","灭霸"]]
report = {}
for words in queries:
    scores = {}   
    for w in words:
        for f, n in inv.get(w, {}).items():
            scores[f] = scores.get(f, 0) + n     
    ranked = [[f, s] for f, s in sorted(scores.items(),
                                        key =lambda kv:kv[1], reverse=True)]
    key = " ".join(words)
    report[key] = {"排名": ranked, "命中文件数": len(scores)}
    print(key, "→", len(scores),"文件 |", ranked)
with open("day33_rank.json", "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)
with open("day33_rank.json", "r", encoding="utf-8") as f:   
    back = json.load(f)
print("一致:", back == report)