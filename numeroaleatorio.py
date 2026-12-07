import random

import time

numero = int(random.randint(0,100))


while True:
    aposta = int(input("adivinhe o número de 0 a 100:"))
    if aposta == numero:
        print("vc ganhou!")
        time.sleep(3.0)
        break
    elif aposta > numero:
        print("muito alto!tente denovo")
    elif numero > aposta:
        print("muito baixo!tente denovo")
    