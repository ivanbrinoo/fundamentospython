print("Suma de contenido texto pares")
texto_numero = input("Introduce números: ")
suma = 0
suma_pares = 0
suma_impares = 0
numero_pares = 0
numero_impares = 0
media = 0
if (texto_numero.isdigit() == False):
    #si no son números
    print("Debes introducir solo números")
else:
    longitud = len(texto_numero)
    for i in range(longitud):
        letra = texto_numero[i]
        numero = int(letra)
        suma += numero
        if (numero % 2 == 0):
            #par
            suma_pares += numero
            numero_pares += 1
        else:
            suma_impares += numero
            numero_impares += 1
    media = suma / longitud
    print(f"Cantidad de números: {longitud}")
    print(f"Cantidad pares: {numero_pares}")
    print(f"Cantidad impares: {numero_impares}")
    print(f"Suma pares: {suma_pares}")
    print(f"Suma impares: {suma_impares}")
    print(f"Suma total: {suma}")    
    print(f"Media total: {media}")
print("Fin de programa")