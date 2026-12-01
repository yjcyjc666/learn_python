from day27_wordstore import WordStore
text = open("day27_blind.txt", encoding="utf-8").read()
words = text.split()
counts = {}
for w in words:
    counts[w] = counts.get(w,0) + 1
store = WordStore("day27_store.json")
for w,n in counts.items():
    store.add(w,n)
store.save()
check = WordStore("day27_store.json")   
back = check.load()
print(back)
print("一致:", back == counts)