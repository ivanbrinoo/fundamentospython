def saludar(nombre):
    print(f"Que tal estas hoy, {nombre}?")

def mostrarDatos(dia, mes):
    print(f"Hoy es el {dia} de {mes}")

print("Metodo parametros")
usuario = input("Escribe tu nombre: ")
saludar(usuario)

mostrarDatos("Lunes", "Noviembre")

print("Fin del programa")