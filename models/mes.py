class Mes:
    def __init__(self, nombre, tempminima, tempmaxima):
        self.nombre = nombre
        self.tempminima = tempminima
        self.tempmaxima = tempmaxima
    def mostrar(self):
        return f"Mes: {self.nombre} | Temp. Mínima: {self.tempminima}°C | Temp. Máxima: {self.tempmaxima}°C"