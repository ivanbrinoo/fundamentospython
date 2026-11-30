def convertirMayusculas(texto):
    return texto.upper()


def convertirMinusculas(texto):
    return texto.lower()

def mostrarMenu():
    print("1.- Convertir a mayusculas")
    print("2.- Convertir a minusculas")
    print("Introduce su opcion deseada")

print("Ejemplo de metodos return")
valor = input("Dame un texto cualquiera: ")
mostrarMenu()
opcion = int(input())
if(opcion == 1):
    valor = convertirMayusculas(valor)
elif(opcion == 2):
    valor = convertirMinusculas(valor)

print(f"{valor}")
print("Fin del programa")