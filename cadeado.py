import time
import random

num1 = random.randint(0,9)
num2 = random.randint(0,9)
num3 = random.randint(0,9)
num4 = random.randint(0,9)

while True:
    print("Acerte todos os números para abrir o cadeado")
    time.sleep
    num1aposta = int(input("Primeiro número: "))
    num2aposta = int(input("Segundo número: "))
    num3aposta = int(input("Terceiro número: "))
    num4aposta = int(input("Quarto número: "))

    if num1aposta == num1 and num2aposta == num2 and num3aposta == num3 and num4aposta == num4:
        print("Parabéns,vc acertou!!!")
        time.sleep(3.5)
        break
    else:
        print("Vc errou,tente denovo")
        time.sleep(3.0)
        continue

    
                    