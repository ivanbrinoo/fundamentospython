# 1. Definimos el método (función) para sumar
def sumar_lista(numeros):
  total = 0
  for n in numeros:
    total += n
  return total


print("Sumar numeros en listas")
listanumeros = []

serie = input("Introduce una serie de numeros: ")

for digito in serie:
  numero = int(digito)

  if numero in listanumeros:
    print(f"El número {numero} está repetido y no se incluirá.")
  else:
    listanumeros.append(numero)

print("Los numeros guardados son:", listanumeros)
print(f"Tienes {len(listanumeros)} numeros guardados")

# 2. Llamamos a nuestro método pasándole la lista
resultado = sumar_lista(listanumeros)
print("La suma total es:", resultado)
