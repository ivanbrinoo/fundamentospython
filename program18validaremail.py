print("Validar Email")
email = input("Introduce email: ")
if (email.find("@") == -1):
    print("No existe @ en la direccion de email")
elif (email.count(".") == 0):
    print("No has puesto el punto en la direccion de email")
elif(email.startswith("@") or (email.endswith("@"))):
    print("El email no puede comenzar ni finalizar con @")
elif(email.startswith(".") or email.endswith(".")):
    print("No puede haber punto al inicio o al final de la direccion de email")
elif(email.count("@") > 1):
    print("El email solamente puede contener un @")
elif(email.find("@") > email.find(".")):
    print("Solo debe haber un punto despues del @")
else:
    ultimopunto = email.rfind(".")
    dominio = email[ultimopunto + 1 :]
    longitud = len(dominio)
    if(longitud >= 2 and longitud <= 4):
        print("Email correcto") 
    else:
        print("No puede haber mas de 4 caracteres despues del punto")
print("Fin del programa")