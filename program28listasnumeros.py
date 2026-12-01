print("Programa listas numeros")
listanumeros = []
numero = int(input("Introduce un numero: "))
while numero != 0:
    listanumeros.append(numero)
    numero = int(input("Ingrese otro numero (0 para salir):"))
print("Los numeros guardados son: ", listanumeros)
print(f"Tienes {len(listanumeros)} numeros guardados")