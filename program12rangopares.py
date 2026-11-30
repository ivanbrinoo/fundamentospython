print("Rango pares-----------------------------------")
inicio = int(input("Inicio del rango: "))
final = int(input("Fin del rango: "))
if (inicio > final):
    print(f"El valor de inicio {inicio} debe ser menor al final: {final}")
else:
    for i in range(inicio , final + 1):
        if(i % 2 == 0):
            print(f"Par: {i}")
print("Fin del programa")