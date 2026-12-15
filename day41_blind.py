import json
def load (path):
    import json
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
def build(data):
    num_keys = [k for k, v in data.items()
                if isinstance(v,(int, float)) and not isinstance(v, bool)]
    str_keys = [k for k, v in data.items() if isinstance(v, str)]
    total = round(sum(data[k] for k in num_keys), 2)
    return{"键数": len(data),
           "数值键": num_keys,
           "数值和": total,
           "文本键": str_keys}
def main():
    data = load("day40_blind.json")
    out = build(data)
    with open("day41_blind.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    with open("day41_blind.json", "r", encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == out)
    print(out)
if __name__ == "__main__":
    main()