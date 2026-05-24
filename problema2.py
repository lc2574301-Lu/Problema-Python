# Programa: Control de cuotas residenciales

al_dia = 0
morosos = 0
total_deuda = 0

cantidad_vecinos = int(input("Ingrese la cantidad de vecinos: "))
cuota = float(input("Ingrese el valor de la cuota mensual: "))

for i in range(cantidad_vecinos):

    print(f"\nVecino {i+1}")

    pago = input("¿El vecino pagó la cuota? (si/no): ").lower()

    if pago == "si":
        print("Vecino al día")
        al_dia += 1

    else:
        print("Vecino moroso")
        morosos += 1
        total_deuda += cuota

print("\nRESULTADOS")
print("Vecinos al día:", al_dia)
print("Vecinos morosos:", morosos)
print("Valor total adeudado:", total_deuda)