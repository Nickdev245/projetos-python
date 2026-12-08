while True:

    primeironumero = float(input("digite o primeiro número:"))
    segundonumero = float(input("digite o segundo número:"))
    operacao = input("digite a operação:").lower()

    if operacao == "+" or operacao == "adição":
        print(f"a resposta é: {primeironumero + segundonumero}")
    elif operacao == "-" or operacao == "subtração":
        print(f"a resposta é: {primeironumero + segundonumero}")
    elif operacao == "*" or operacao == "multiplicação":
        print(f"a resposta é: {primeironumero * segundonumero}")
    elif operacao == "/" or operacao == "divisão":
        print(f"a resposta é: {primeironumero / segundonumero}")
    elif operacao == "/" and segundonumero == 0:
        print("não da para dividir por zero")
    else:
        break
