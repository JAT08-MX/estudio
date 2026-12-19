total = 0
carro_caro = "" 
costo_alto = 0
garaje = {"Mustang GT500": 2800000,
        "Raptor R": 2500000,
            "Cherokee SRT": 800000, 
            "BMW M4": 1800000,
            "Mustang 2008": 80000}

for carro, precio in garaje.items():
    print("Carro: ", carro, " tiene un costo de: ", precio)


for precio in garaje.values():
    total = total + precio

print("El costo total de todo el garaje es de: ", total)

for carro, precio in garaje.items():
    if precio > costo_alto:
        costo_alto = precio
        carro_caro = carro


print("El carro mas costoso que tenemos actualmente es: ", carro_caro,"con un costo de: ", costo_alto)

nombre = input("Que carro buscabas: ")

if nombre in garaje:
    print("El precio es:", garaje[nombre])
else:
    print("no existe")