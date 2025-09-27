#Programa: Invertir Numeros

# Arreglo para guardar los 6 numeros
numeros = []

#Registrar los numeros
for i in range(6):
    num = int(input(f"Ingrese el numero {i+1}: "))
    numeros.append(num)

print(f"Original: {numeros}")

#Metodo para invertir el arreglos
numeros.reverse()

print(f"Invertido: {numeros}")