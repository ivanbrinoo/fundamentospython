print("Programa de Tuplas")
productos = ("Arroz", "Pan", "Macarrones", "Carne")
print(f"Primer producto: {productos[0]}")
print(f"Numero de productos: {len(productos)}")
#No podemos modificar, ni crear ni borrar
#Recorremos todos los elementos dentro de un conjunto
for i in range(len(productos)):
    print(f"- {productos[i]}")
#Bucles de referencia
for producto in productos:
    print(f"- {producto}")