import requests
import time

while True:

    try:

        user = input("Seu nome(digite sair para sair): ")
        if user == "sair":
            break
        nickname = input("Seu nome no Chess.com(digite sair para sair): ").strip().lower()
        if nickname == "sair":
            break

        realuser = {"User-Agent": user}

        url = requests.get(f"https://api.chess.com/pub/player/{nickname}/stats",headers = realuser)

        blitz = url.json()["chess_blitz"]["last"]["rating"]
        rapid = url.json()["chess_rapid"]["last"]["rating"]
        bullet = url.json()["chess_bullet"]["last"]["rating"]
        daily = url.json()["chess_daily"]["last"]["rating"]

        tipopartida = input("Qual tipo de partida(digite sair para sair): ").strip().lower()

        if tipopartida == "blitz":
            print(f"rating: {blitz}")
            time.sleep(5.0)

        elif tipopartida == "rapid" or tipopartida == "rapido":
            print(f"rating: {rapid}")
            time.sleep(5.0)

        elif tipopartida == "bullet":
            print(f"rating: {bullet}")
            time.sleep(5.0)

        elif tipopartida == "daily":
            print(f"rating: {daily}")
            time.sleep(5.0)

        elif tipopartida == "sair":
            break


    except KeyError:
        print("Coloque um nome ou partida válida")
        time.sleep(3.0)
        continue
    except requests.exceptions.ConnectionError:
        print("Vc está sem internet")
        time.sleep(3.0)
        continue
    except requests.exceptions.JSONDecodeError:
        print("Erro,tente denovo")
        time.sleep(3.0)
        continue




