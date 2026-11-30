# 1. Pedimos el DNI al usuario
dni = input("Escribe tu DNI (8 números y 1 letra): ")

# 2. Comprobamos que tiene 9 caracteres en total
if len(dni) == 9:
    # Separamos los 8 números y la letra que escribió el usuario
    numeros = dni[0:8]
    letra_usuario = dni[8].upper()

    # Calculamos la letra que le toca según los números
    letras = "TRWAGMYFPDXBNJZSQVHLCKET"
    resto = int(numeros) % 23
    letra_correcta = letras[resto]

    # Mostramos ambas letras para comprobarlas
    print(f"Has escrito la letra: {letra_usuario}")
    print(f"La letra que corresponde es: {letra_correcta}")

    # Comprobamos si coinciden
    if (letra_usuario == letra_correcta):
        print("Resultado: El DNI es VÁLIDO")
    else:
        print("Resultado: El DNI es INCORRECTO")
else:
    print(f"Has escrito {len(dni)} caracteres.")
    print("Error: El DNI debe tener exactamente 8 números y 1 letra (9 caracteres).")
