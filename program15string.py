print("Clase string")
texto = "primero python"
#Vamos a ir probando diferentes métodos y ver que hacen
print(f"upper(): {texto.upper()}")
print(f"función len(): {len(texto)}")
print(f"replace(o, @): {texto.replace("o", "@")}")
print(f"Letra 12: {texto[12]}")
print(f"find(py): {texto.find("py")}")
print(f"find(w): {texto.find("w")}")
print(f"startswith(A): {texto.startswith("A")}")
print(f"endswith(on): {texto.endswith("on")}")
print(f"isdigit(): {texto.isdigit()}")
print(f"isalpha(): {texto.isalpha()}")
print(f"isalnum(): {texto.isalnum()}")
print(f"count(i): {texto.count("i")}")
#Vamos a visualizar como funciona substring
substring = texto[2:5]
print(f"texto[2:5]: {substring}")
#podemos recorrer letra a letra los elementos de la palabra
#posicion 0 a len() - 1
longitud = len(texto)
for i in range(longitud):
    letra = texto[i]
    print(f"letra[{i}]: {letra}")
#Podemos averiguar si lo que nos ha dado un usuario son 
#números (por ejemplo)
print("Dame numeros: ")
aux = input()
if (aux.isdigit()):
    print(f"Has introducido numeros, adelante!!! {aux}")
else:
    print(f"No me has dado numeros!!!!! {aux}")
print("Fin de programa")
