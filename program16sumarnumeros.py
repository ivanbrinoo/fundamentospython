print("Sumar texto con números")
#queremos recuperar el texto con los número
# "1234"
texto_numeros = input("Introduce números: ")
suma = 0
longitud = len(texto_numeros)
for i in range(longitud):
    #recuperamos cada letra del texto
    letra = texto_numeros[i]
    #convertimos cada letra a numero
    numero = int(letra)
    suma += numero
print(f"La suma de {texto_numeros} es {suma}")
print("Fin de programa")