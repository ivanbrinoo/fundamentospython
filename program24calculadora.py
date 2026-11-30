from libreria24calculadora import multiplicar, sumarNumeros, restarNumeros, mostrarMenu
print("Calculadora")
numero1 = int(input("Escribe numero 1: "))
numero2 = int(input("Escribe numero 2: "))
mostrarMenu()
opcion = int(input())
while(opcion != 0):
    resultado = 0
    
    if (opcion == 1):
        resultado = sumarNumeros(numero1, numero2)
    elif(opcion == 2):
        resultado = restarNumeros(numero1, numero2)
    elif(opcion == 3):
        resultado = multiplicar(numero1, numero2)
    print(f"El resultado de la operacion es: {resultado}")
    mostrarMenu()
    opcion = int(input())
print("Fin del programa")
