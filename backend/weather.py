import requests

# Getting weather using OpenMeteo
# Coordinates for Berlin, Germany
LAT = 52.52
LON = 13.40

url = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&current_weather=true"
response = requests.get(url)
data = response.json()

current = data['current_weather']
print(f"Temperature: {current['temperature']}°C")
print(f"Wind Speed: {current['windspeed']} km/h")   