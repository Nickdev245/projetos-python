import requests

while True:

try:
    
    cep = input("digite seu cep:")

    if cep == "sair"
        break

    url = requests.get(f"https://brasilapi.com.br/api/cep/v1/{cep}")

    estado = url.json()["state"]
    cidade = url.json()["city"]
    bairro = url.json()["neighborhood"]
    rua = url.json()["street"]

    print(f"Estado:{estado}")
    print(f"Cidade:{cidade}")
    print(f"Bairro:{bairro}")
    print(f"Rua:{rua}")

except KeyError:
    print("Digite um cep válido")
    time.sleep(3.0)
except requests.exceptions.ConnectionError
    print("Vc está sem internet")
    time.sleep(3.0)
    

