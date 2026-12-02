def controlAplicaciones():
    try:
        numero = int(input("Ingrese un numero: "))
        print(f"Su numero es: {numero}")
        numero2 = int(input("Ingrese otro numero: "))
        division = int(numero / numero2)
        print(f"Division: {division}")
    except ValueError:
        print("No has introducido numeros")
    except ZeroDivisionError:
        print("No puede dividir entre 0")
    except:
        print("Ha ocurrido un error general")
    finally:
        print("Esto es el final, con error o sin el")

print("Control de excepciones")
controlAplicaciones()
print("Fin de programa")