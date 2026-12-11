import requests

while True:
    cidade = input("digite o nome da cidade:")

    url = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={cidade}&count=10&language=en&format=json")
    geocodingjson = url.json()

    lat = url.json()["results"][0]["latitude"]
    lon = url.json()["results"][0]["longitude"]

    url1 = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m&current_weather")
    weatherjson = url1.json()

    vlcdadevento = url1.json()["current_weather"]["windspeed"]
    temperatura = url1.json()["current_weather"]["temperature"]

    print(f"A velocidade do vento atual é:{vlcdadevento},a temperatura é:{temperatura}C°")

