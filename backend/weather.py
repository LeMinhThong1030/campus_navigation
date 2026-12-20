from backend import OUT_FILE
import os
import json
import time
import urllib.request

locationData = os.path.join(OUT_FILE, "locations.json")
with open(locationData, "r", encoding="utf-8") as f:
    locations = json.load(f).get("locations", [])

for location in locations:
    if location.get("name") == "Vietnamese German University":
        lat = location["lat"]
        lon = location["long"]

LATITUDE = lat
LONGTITUDE = lon

URL = (
    f"https://api.open-meteo.com/v1/forecast?"
    f"latitude={LATITUDE:.6f}&longitude={LONGTITUDE:.6f}"
    f"current=is_day,rain,showers,weather_code&"
    f"timezone=Asia%2FBangkok"
)

