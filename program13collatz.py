print("Inicio programa Collatz")
#Si es par dividimos entre 2
#Si en impar multiplicamos por 3 y sumamos 1
numero = int(input("Escribe un numero: "))
while(numero != 1):
    if (numero % 2 == 0):
        numero = int(numero / 2)
    else:
        numero = int(numero * 3 + 1)
    print(numero)
print("Fin de programa Collatz")