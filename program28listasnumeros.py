print("Programa listas numeros")
listanumeros = []
longitud = len(listanumeros)
numero = int(input("Ingrese el segundo numero: "))
while numero != 0:
    listanumeros.append(numero)
    numero = int(input("Ingrese otro numero (0 para salir):"))
print("Los numeros guardados son: ", listanumeros)
print(f"Tienes {len(listanumeros)} numeros guardados")