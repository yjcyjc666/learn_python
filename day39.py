import json
import requests
def fetch_weather(city,lat,lon):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {"latitude":lat,"longitude":lon,"current_weather":"true"}
    try:
        r = requests.get(url, params=params, timeout=8)
        if r.status_code != 200:
            return None
        return r.json()["current_weather"]["temperature"]
    except requests.exceptions.RequestException:
        return None
CITIES = [("广州", 23.13, 113.26), ("北京", 39.90, 116.40), ("上海", 31.23, 121.47)]
def build_report(data, skipped):
    best = None
    lowest = None
    for city, t in data.items():
        if best is None or t > best[1]:
            best = [city, t]
        if lowest is None or t < lowest[1]:
            lowest = [city, t]
    ranked = [[city, t] for city, t in
                     sorted(data.items(), key=lambda kv:kv[1], reverse=True)]
    average = round(sum(data.values()) / len(data), 2)
    return {"城市数": len(data),
            "各城温度": data,
            "统计":{
                "最高": best,
                "最低": lowest,
                "均值":average
                },
            "降序排名":ranked,
            "跳过数": skipped}
def main():
    data = {}
    skipped = 0
    for city, lat, lon in CITIES:
        t = fetch_weather(city, lat, lon)
        if t is None:
            skipped += 1
        else:
            data[city] = t
    print("拿到:", data, "跳过:", skipped)
    report = build_report(data, skipped)
    with open("day39_board.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open("day39_board.json", "r", encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == report)
    print("城市数:", report["城市数"])
    print("最高:", report["统计"]["最高"],
          "最低:", report["统计"]["最低"],
          "均值:", report["统计"]["均值"])
    print("降序排名:", report["降序排名"])
    print("跳过数:", report["跳过数"])
if __name__ == "__main__":
    main()