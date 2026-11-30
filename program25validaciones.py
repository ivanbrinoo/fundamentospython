import libreria25validaciones as validaciones

print("Validar Email")
email_usuario = input("Introduce email: ")
validaciones.validaremail(email_usuario)

print("\nValidar DNI")
dni_usuario = input("Introduce tu DNI completo (8 números y letra): ")
if validaciones.comprobardni(dni_usuario):
    print("DNI correcto")
else:
    print("DNI incorrecto")

print("Fin del programa")
