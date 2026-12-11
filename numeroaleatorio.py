import random
import time

numeroaleatorio = random.randint(0,100)

while True:
    chute = int(input("chute o numero:"))

    if chute == numeroaleatorio:
        print("vc ganhou!")
        time.sleep(3.0)
        break

    elif chute > numeroaleatorio:
        print("muito alto!")
        time.sleep(1.0)

    elif chute < numeroaleatorio:
        print("muito baixo!")
        time.sleep(1.0)

    
    