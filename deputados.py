import requests


while True:

    nomeDeputado = input("digite o nome do deputado federal:")


    api = requests.get(f"https://dadosabertos.camara.leg.br/api/v2/deputados?nome={nomeDeputado}&formato=json")

    json = api.json()

    print(f"Nome:{json['dados'][0]['nome']}-Partido:{json['dados'][0]['siglaPartido']}-Email:{json['dados'][0]['email']}")
