import requests

while True:
    cep = input("digite seu cep:")

    url = requests.get(f"https://brasilapi.com.br/api/cep/v1/{cep}")

    estado = url.json()["state"]
    cidade = url.json()["city"]
    bairro = url.json()["neighborhood"]
    rua = url.json()["street"]

    print(f"Estado:{estado}")
    print(f"Cidade:{cidade}")
    print(f"Bairro:{bairro}")
    print(f"Rua:{rua}")
    

