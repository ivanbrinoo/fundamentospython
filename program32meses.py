from models.mes import Mes
print("Programa temperatura en el mes")
# 1. Guardamos lo que escribe el usuario en variables
nombre = input("Escribe el nombre: ")
temp_min = int(input("Escribe la temperatura mínima: "))
temp_max = int(input("Escribe la temperatura máxima: "))
temperatura_media = int((temp_max + temp_min) / 2)

# 2. Creamos el objeto (instancia) pasando los datos al __init__
mi_mes = Mes(nombre, temp_min, temp_max)


# 3. Llamamos al método desde el objeto creado
print(mi_mes.mostrar())
print(f"Temperatura media en {nombre}: {temperatura_media}°")