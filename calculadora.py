while True:
    numero1 = float(input("digite o primeiro numero:"))
    numero2 = float(input("digite o segundo numero:"))
    operação = input("digite a operação:").strip.lower()

    if operação == "+" or operação == "adição":
        print(f"a resposta é:{numero1 + numero2}")

    elif operação == "-" or operação == "subtração":
        print(f"a resposta é:{numero1 - numero2}")

    elif operação == "*" or operação == "multiplicação":
        print(f"a resposta é:{numero1 * numero2}")

    elif operação == "/" or operação == "divisão":
        print(f"a resposta é{numero1 / numero2}")

    elif operação == "/" and numero2 == 0:
        print("não é possivel dividir por zero")

    elif operação == "sair":
        break

    else:
        break
