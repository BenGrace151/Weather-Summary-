import json, time, datetime, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "home-weather-page"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception:
            if attempt == 2:
                raise
            time.sleep(10)

API = "https://api.weather.gov"
HERE = "40.0507,-77.5206"
points = get(f"{API}/points/{HERE}")["properties"]
station = get(points["observationStations"])["features"][0]["id"]
data = {
    "time": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "forecast": get(points["forecast"])["properties"]["periods"],
    "hourly": get(points["forecastHourly"])["properties"]["periods"][:30],
    "obs": get(station + "/observations/latest")["properties"],
    "alerts": [{"event": a["properties"]["event"], "end": a["properties"].get("ends") or a["properties"].get("expires")} for a in get(f"{API}/alerts/active?point={HERE}")["features"]],
}
with open("site/data.json", "w") as f:
    json.dump(data, f)
