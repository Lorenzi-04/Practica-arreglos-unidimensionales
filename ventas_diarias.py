# Programa: Ventas diarias

# Arreglo para guardar las ventas de los 7 días
ventas = []

# Registro de ventas
for i in range(7):
    venta = float(input(f"Ingrese la venta del día {i+1}: "))
    ventas.append(venta)

# Cálculos
total = sum(ventas)                       
promedio = total / 7                      
maximo = max(ventas)                      
dia_maximo = ventas.index(maximo) + 1     # Día de la venta máxima (index inicia en 0)

print("------------------------")
print(f"Total vendido en la semana: {total}")
print(f"Promedio diario: {promedio:.2f}")
print(f"Día con la venta máxima: Día {dia_maximo} con {maximo}")
