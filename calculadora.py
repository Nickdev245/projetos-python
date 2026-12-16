while True:
    numero1 = float(input("digite o primeiro número: "))
    numero2 = float(input("digite o segundo número: "))
    operação = input("digite a operação").strip.lower()

    try:

        if operação == "+" or operação == "adição":
            print(f"o resultado é:{numero1 + numero2}")

        elif operação == "-" or operação == "subtração":
            print(f"o resultado é:{numero1 - numero2}")

        elif operação == "/" or operação == "divisão":
            print(f"o resultado é:{numero1 / numero2}")

        elif operação == "*" or operação == "multiplicação":
            print(f"o resultado é:{numero1 * numero2}"}

    except ZeroDivisionError:
            print("não é possível dividir por zero")
            
