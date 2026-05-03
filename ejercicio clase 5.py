mes = 1
total = 0

while mes <= 6:
    try:
        ingreso = float(input(f"Ingresá el ingreso del mes {mes}: "))

        if ingreso < 0:
            print("Error: el ingreso no puede ser negativo. Intentá de nuevo.")
            continue

        total += ingreso
        mes += 1

    except ValueError:
        print("Error: ingresá un número válido.")

promedio = total / 6

print("\nResumen financiero:")
print(f"Total acumulado: ${total}")
print(f"Promedio mensual: ${promedio}")