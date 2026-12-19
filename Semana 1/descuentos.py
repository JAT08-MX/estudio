compra = float(input("¿Cual fue el total de tu compra? "))

if compra >= 1000:
    descuento20 = compra * 0.20
    total_pagar20 = compra - descuento20
    total = round (total_pagar20 , 2)
    redondeo20 = round (descuento20 , 2)
    print("se le hizo un descuento de: ", redondeo20 , " su total a pagar es de: ", total )

elif compra >= 500:
    descuento10 = compra * .10
    total_pagar10 = compra - descuento10
    total = round  (total_pagar10,2)
    redondeo10 = round (descuento10 , 2)
    print("se le hizo un descuento de: ", redondeo10 , " su total a pagar es de: ", total)

else:
    descuento = 0
    total_pagar = compra - descuento
    total = round  (total_pagar,2)
    print("No se le aplico descuento ya que su compra fue menos de $500, su total a pagar es de: ", total)
    
    