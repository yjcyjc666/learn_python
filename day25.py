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
cities = [("广州", 23.13, 113.26),("北京", 39.90, 116.40),("上海", 31.23, 121.47)]
for city, lat, lon in cities:
    temp = fetch_weather(city, lat, lon)
    if temp is not None:
        print(f"{city}: {temp}℃")
    else:
        print(f"跳过: {city} 拿不到数据")