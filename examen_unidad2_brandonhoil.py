

#Una tienda  de tecnolod¿gia necesita un   isistema para registrar las ventas del dia y generar un reporte de comisiones para los vendedores
i = 1
numero_venta = 1
print("  === Siatema De Venta ===")
venta = int(input("Cunatas ventas se van aregistra? "))

while i <= venta :
    print(f"  --- Venta {numero_venta} ----")
    nombre = input(f"Nombre del evndedor {numero_venta}:  ")
    monto = int(input  (f"Monto de la venta {numero_venta}:$"))
    i = i +1
    numero_venta = numero_venta + 1

if monto >= 500:
    comission = monto%3
    porcentaje = 3

print ("  === Reporte De Comision ===")
print ("Vendedor      Monto      Comision%      Comision%")
print ("-------------------------------------------------")
print (f"{nombre}        {monto}     {porcentaje}      {comission}")