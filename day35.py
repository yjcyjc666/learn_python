import json
import math
with open("day31_inverted.json","r",encoding="utf-8") as f:
    inv = json.load(f)
queries = [["检索","RAG"],
           ["检索","RAG","灭霸"]]
report = {}
k1, b = 1.5, 0.75
doclen = {}
for w, postings in inv.items():
    for f , n in postings.items():
        doclen[f] = doclen.get(f,0) + n
N = len(doclen)
avgdl = sum(doclen.values()) / N
for words in queries:
    scores = {}  
    idf_map = {}
    for w in words:
        df = len(inv.get(w, {}))
        idf = math.log(1 + (N - df + 0.5) / (df + 0.5)) if df else 0.0
        idf_map[w] = round(idf,4)
        for f, n in inv.get(w, {}).items():
            denom = n +  k1 * (1 - b + b * doclen[f]/avgdl)
            scores[f] = scores.get(f, 0) + idf * (n * (k1 + 1)) / denom  
    ranked = [[f, round(s,3)] for f, s in sorted(scores.items(),
                                        key =lambda kv:kv[1], reverse=True)]
    key = " ".join(words)
    report[key] = {"排名": ranked, "命中文件数": len(scores),"IDF": idf_map}
    print(key, "→", len(scores),"文件 |", ranked)
    top = ranked[0][0] if ranked else ""
    print("    冠军:",top,"| 小众/灭霸系:", top.startswith("article"))
with open("day35_bm25.json", "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)
with open("day35_bm25.json", "r", encoding="utf-8") as f:   
    back = json.load(f)
print("一致:", back == report)