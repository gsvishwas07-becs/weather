import json
import urllib.request

URL = "https://api.open-meteo.com/v1/forecast?latitude=12.917&longitude=74.8560&current=temperature_2m,wind_speed_10m&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m&timezone=Asia%2FKolkata"

with urllib.request.urlopen(URL) as response:
    data = json.loads(response.read().decode())

w = data["current"]
print("Mangalore Weather")
print("Temperature:", w["temperature_2m"], "C")
print("Wind Speed:", w["wind_speed_10m"], "km/h")
print("Time:", w["time"])
