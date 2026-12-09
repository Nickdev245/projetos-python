import requests

def clima():
    while True:
        cidade = input("qual o nome da sua cidade:")
        url1 = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={cidade}&count=10&language=en&format=json")
        json = url1.json()
        lat = json["results"][0]["latitude"]
        lon = json["results"][0]["longitude"]
        url2 = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m&current_weather=True")
        json2 = url2.json()
        clima = json2["current_weather"]["temperature"]
        print(f"a temperatura atual em {cidade} é {clima}")

clima()