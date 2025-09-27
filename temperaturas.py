#Programa: calcular la temperatura de 10 dias 

# Arreglo para guardar las temeperaturas de los 10 días
temperaturas = []

for i in range(10):
    temperatura = float(input(f"Ingrese la temperatura del dia {i+1}: "))
    temperaturas.append(temperatura)

#Calculos
temp_maxima = max(temperaturas)
temp_minima = min(temperaturas)
temp_promedio = sum(temperaturas) / len(temperaturas) 
dias_calor = sum(1 for t in temperaturas if t > 30)  # Contar días > 30°C

print("------------------------")
print(f"Temperatura más alta: {temp_maxima}°C")
print(f"Temperatura más baja: {temp_minima}°C")
print(f"Promedio de temperaturas: {temp_promedio:.2f}°C")
print(f"Número de días con más de 30°C: {dias_calor}")