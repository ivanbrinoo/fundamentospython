class Persona:
    def __init__(self, nombre, ape, anyo, pais):
        # Aqui declaramos las propiedades
        self.nombre = nombre
        self.apellidos = ape
        self.anyonacimiento = anyo
        self.pais = pais
        self.__peso = 50
    def __metodoPrivado(self):
        print("Metodo privado solo para Persona")
        
    def __str__(self):
        return f"{self.nombre}, {self.getEdad()} años"

    def getNombreCompleto(self, descripcion):
        self.__metodoPrivado()
        print(f"Peso: {self.__peso}")
        return self.nombre + " " + self.apellidos + ", " + descripcion
    def getEdad(self):
        return 2026 - self.anyonacimiento
