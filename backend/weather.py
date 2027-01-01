from backend.header import OUT_FILE
from backend.graphGeojson import locations
import os
import json
import urllib.request
import urllib.parse

lat, lon = 0.0, 0.0
for location in locations:
    if location.get("name") == "Vietnamese German University":
        lat = location["lat"]
        lon = location["lon"]

LATITUDE = lat
LONGITUDE = lon
params = urllib.parse.urlencode(
    {
        "latitude": f"{LATITUDE:.6f}",
        "longitude": f"{LONGITUDE:.6f}",
        "current": "is_day,rain,showers,weather_code",
        "timezone": "Asia/Bangkok"
    }, safe=","
)
URL = f"https://api.open-meteo.com/v1/forecast?{params}"


def exportWeatherJson():
    with urllib.request.urlopen(URL, timeout=10) as response:
        # Read bytes object and convert it into Python object
        data = json.loads(response.read())

    json_data = {}
    json_data["weathers"] = data
    filePath = os.path.join(OUT_FILE, "weathers.json")
    with open(filePath, mode="w", encoding="utf-8") as f:

        # Write the weather data into a json file
        json.dump(json_data, f, ensure_ascii=False, indent=2)

exportWeatherJson()
with open(os.path.join(OUT_FILE, "weathers.json"), mode="r", encoding="utf-8") as f:
    weathers = json.load(f).get("weathers", {})
current = weathers.get("current")