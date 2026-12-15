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
CITIES = [("广州", 23.13, 113.26), ("北京", 39.90, 116.40), ("上海", 31.23, 121.47), ("成都", 30.57, 104.07)]
def build_report(data, skipped):
    best = None
    lowest = None
    for city, t in data.items():
        if best is None or t > best[1]:
            best = [city, t]
        if lowest is None or t < lowest[1]:
            lowest = [city, t]
    average = round(sum(data.values()) / len(data), 2)
    ranked = [[city, t] for city, t in
                         sorted(data.items(), key=lambda kv:kv[1], reverse=True)]
    pass_city = [city for city, t in ranked if t > average]
    return {"城市温度": data,
            "最热": best,
            "最冷": lowest,
            "平均温度":average,
            "达标城市": pass_city,
            "失败数": skipped}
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
    with open("day41_quiz.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open("day41_quiz.json", "r", encoding="utf-8") as f:
        back = json.load(f)
    print("一致:", back == report)
    print("城市温度:", report["城市温度"])
    print("最热:", report["最热"],
          "最冷:", report["最冷"],
          "平均温度:", report["平均温度"])
    print("达标城市:", report["达标城市"])
    print("失败数:", report["失败数"])
if __name__ == "__main__":
    main()