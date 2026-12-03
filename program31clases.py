from models.persona import Persona
print("Programa personas")
person = Persona("Pepito", "Python", 1970, "Portugal")
person1 = Persona("Otra", "Persona", 1999, "Francia")
person2 = Persona("Tercera", "Persona", 1997, "Senegal")
lista = [person, person1, person2]
for p in lista:
    print(p)
print("----------------------------------------------------------")
person.nombre = "Juan"
person.apellidos = "Python"
person.anyonacimiento = 2000
person.pais = "España"
print(person.getNombreCompleto("una descripcion como otra cualquiera"))
print(f"Pais: {person.pais}, Año de nacimiento: {person.anyonacimiento}")
print(f"Edad: {person.getEdad()}")

print("Fin del programa")