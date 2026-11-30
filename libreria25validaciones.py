def validaremail(email):
    if email.find("@") == -1:
        print("No existe @ en la direccion de email")
        return False
    elif email.count(".") == 0:
        print("No has puesto el punto en la direccion de email")
        return False
    elif email.startswith("@") or email.endswith("@"):
        print("El email no puede comenzar ni finalizar con @")
        return False
    elif email.startswith(".") or email.endswith("."):
        print("No puede haber punto al inicio o al final de la direccion de email")
        return False
    elif email.count("@") > 1:
        print("El email solamente puede contener un @")
        return False
    elif email.find("@") > email.find("."):
        print("Solo debe haber un punto despues del @")
        return False
    else:
        ultimopunto = email.rfind(".")
        dominio = email[ultimopunto + 1:]
        longitud = len(dominio)
        if 2 <= longitud <= 4:
            print("Email correcto")
            return True
        else:
            print("No puede haber mas de 4 caracteres despues del punto")
            return False


def getletradni(numero_dni):
    letras = "TRWAGMYFPDXBNJZSQVHLCKE"
    resto = int(numero_dni) % 23
    return letras[resto]


def comprobardni(dni):
    dni = dni.strip().upper()
    if len(dni) != 9:
        return False
    
    numero = dni[:-1]
    letra = dni[-1]
    
    if not numero.isdigit():
        return False
        
    return getletradni(numero) == letra
