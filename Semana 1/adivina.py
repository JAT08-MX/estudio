import random
secreto = random.randint(1, 100)
intentos = 1
elige = int(input("elige un numero: "))


while elige != secreto and intentos < 7:
    if elige > secreto:
        print("el numero secreto es menor")
    elif elige < secreto:
        print("el numero secreto es mayor")
    
    elige = int(input("elige un numero: "))
    intentos = intentos + 1

if elige == secreto:
    print("¡Acertaste en", intentos , "intentos!")
else:
    print("Perdiste, el número era", secreto)     
