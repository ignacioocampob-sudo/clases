import requests

url = "https://v3.football.api-sports.io/fixtures"
headers = {"x-apisports-key": "23e29f4f9de8e6abf61c12db116dd489"}
params = {"league": 140, "season": 2024}  # 140 = La Liga

response = requests.get(url, headers=headers, params=params)
data = response.json()

for fixture in data.get("response", []):
    home = fixture["teams"]["home"]["name"]
    away = fixture["teams"]["away"]["name"]
    date = fixture["fixture"]["date"]
    print(f"{date}: {home} vs {away}")