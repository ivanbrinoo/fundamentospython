from libreria25validaciones import validaremail, comprobardni

print("Validar Email")
email_usuario = input("Introduce email: ")
validaremail(email_usuario)

print("\nValidar DNI")
dni_usuario = input("Introduce tu DNI completo (8 números y letra): ")

if comprobardni(dni_usuario):
    print("DNI correcto")
else:
    print("DNI incorrecto")

print("Fin del programa")
