import json
import urllib.request

URL = "https://api.open-meteo.com/v1/forecast?latitude=12.9172&longitude=74.8560&current_weather=true&timezone=Asia%2FKolkata"

with urllib.request.urlopen(URL) as response:
    data = json.loads(response.read().decode())

w = data["current_weather"]
print("Mangalore Weather")
print("Temperature:", w["temperature"], "C")
print("Wind Speed:", w["windspeed"], "km/h")
print("Time:", w["time"])
