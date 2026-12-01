print("Programa de listas")
listanumeros = [8,4,2,6,8,10,1,10,30,55,99,223]
listanombres = ["Diana","Juan","Pedro","María","Ana", "Andrea","Luis","Marta","Sofía"]
# Buscamos la primera posicion de la listanombres
print(f"Primer nombre: {listanombres[0]}")
# Mostramos la lista completa de numeros
print(listanumeros)
# Podemos añadir un elemento al final
listanombres.append("Lucia Nuevo")
print(f"Ultimo elemento: {listanombres[9]}")
# Longitud de los elementos
longitud = len(listanombres)
print(f"Nº de elementos en nombres: {longitud}")
#Insertamos un nuevo nombre en listanombres
listanombres.insert(0,"Lucia")
print(f"Primer elemento en listanombres: {listanombres[0]}")
print(f"Segundo elemento en listanombres: {listanombres[1]}")
#Eliminamos por un objeto
listanombres.remove("Lucia")
print(f"Primer elemento en listanombres: {listanombres[0]}")
#Eliminamos por posicion
listanombres.pop(0)
#Eliminamos por indice
listanombres.pop(0)
#Eliminamos por rango
del listanombres[0:2]
#Podemos borrar toda la lista
# listanombres.clear()
#Ordenamos la lista de forma ascendente
print("-------------------------NUMEROS ASCENDENTE-------------------------------")
listanumeros.sort()
print(listanumeros)
#Ordenamos de forma descendente
listanumeros.sort(reverse=True)
print("-------------------------NUMEROS DESCENDENTE-------------------------------")
print(listanumeros)
print("Fin del programa")