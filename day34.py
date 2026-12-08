import json
import math
with open("day31_inverted.json","r",encoding="utf-8") as f:
    inv = json.load(f)
all_files = set()
for hit in inv.values():
    all_files.update(hit.keys())
N = len(all_files)
queries = [["检索","RAG"],
           ["检索","RAG","灭霸"]]
report = {}
for words in queries:
    scores = {}  
    idf_map = {}
    for w in words:
        df = len(inv.get(w, {}))
        idf = math.log(N / df) if df else 0.0 
        idf_map[w] = round(idf,4)
        for f, n in inv.get(w, {}).items():
            scores[f] = scores.get(f, 0) + n * idf    
    ranked = [[f, round(s,3)] for f, s in sorted(scores.items(),
                                        key =lambda kv:kv[1], reverse=True)]
    key = " ".join(words)
    report[key] = {"排名": ranked, "命中文件数": len(scores),"IDF": idf_map}
    print(key, "→", len(scores),"文件 |", ranked)
    top = ranked[0][0] if ranked else ""
    print("    冠军:",top,"| 仍是小说文档:", top.startswith("article"))
with open("day34_tfidf.json", "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)
with open("day34_tfidf.json", "r", encoding="utf-8") as f:   
    back = json.load(f)
print("一致:", back == report)