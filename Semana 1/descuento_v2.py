compra = float(input("¿Cual fue el total de tu compra? $"))

if compra >= 1000:
    porcentaje = 0.20
elif compra >= 500:
    porcentaje = 0.10
else:
    porcentaje = 0

descuento = compra * porcentaje
total = compra - descuento
redondeo_descuento = round(descuento , 2)
redondeo_total = round(total , 2)
print("El total de tu compra fue: $", compra , " se te realizara un descuento de: $", redondeo_descuento, " pagaras en total: $", redondeo_total)
