import random
secreto = random.randint(1, 100)
intento = 1

numero = int(input("elige un numero: "))

while numero != secreto and intento < 7:
    if numero < secreto:
        print("el numero secreto es mayor")
    elif numero > secreto:
        print("el numero secreto es menor")
    numero = int(input("elige un numero: "))
    intento = intento + 1

if numero == secreto:
    print("Ganaste el numero secreto era: ", secreto, " realizaste ", intento, " intentos")
else:
    print("perdiste el numero secreto era: ", secreto, "realizaste ", intento, " intentos")