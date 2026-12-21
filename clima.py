import requests
import time

while True:

try:
    
    cidade = input("digite sua cidade:")

    if cidade == "sair"
        break

    geocodingapi = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={cidade}&count=10&language=en&format=json")

    lat = geocodingapi.json()["results"][0]["latitude"]
    lon = geocodingapi.json()["results"][0]["longitude"]

    weatherapi = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m&current=temperature_2m,wind_speed_10m")

    temperatura = weatherapi.json()["current"]["temperature_2m"]
    vlcvento = weatherapi.json()["current"]["wind_speed_10m"]

    print(f"A temperatura atual é:{temperatura}C°,a velocidade do vento é {vlcvento}")
    time.sleep(5.0)

except requests.exceptions.ConnectionError:
    print("Vc está sem internet")
    time.sleep(3.0)
except KeyError:
    print("Digite uma cidade válida")
