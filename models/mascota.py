
class Mascota:
    def __init__(self, nombre, tipo):
        self.nombre = nombre
        self.tipo = tipo
        self.adoptado = False

    def __str__(self):
        estado = "Adoptada" if self.adoptado else "Disponible"
        return f"{self.nombre} ({self.tipo}) - {estado}"
