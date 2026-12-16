import requests
url = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 23.13, "longitude": 113.26, "current_weather": "true"}
r = requests.get(url, params=params, timeout=8)
print("状态码", r.status_code)
data = r.json()
print("温度", data["current_weather"]["temperature"])
print("天气代码", data["current_weather"]["weathercode"])
