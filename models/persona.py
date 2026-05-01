class Persona:
    def __init__(self, nombre: str, edad: int):
        self.nombre = nombre
        self.edad = edad

    def presentarse(self):
        print(f"Mi nombre es {self.nombre} y tengo {self.edad} años.")


class Adoptante(Persona):
    def __init__(self, nombre: str, edad: int):
        super().__init__(nombre, edad)
        self.mascotas = []

    def agregar_mascota(self, mascota):
        self.mascotas.append(mascota)