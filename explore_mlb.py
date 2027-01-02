import requests
import json

url = "https://statsapi.mlb.com/api/v1/people/665489/stats?stats=season&group=hitting&season=2025"

response = requests.get(url, timeout=30)
response.raise_for_status()

player_sample_stats = response.json()

with open("data/raw/mlb/player_sample_stats.json", "w") as file:
    json.dump(player_sample_stats, file, indent=4)
