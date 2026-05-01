class Refugio:
    def __init__(self):
        self.__mascotas = []

    def registrar_mascota(self, mascota):
        """
        Agrega una mascota al refugio.
        """
        self.__mascotas.append(mascota)

    def listar_disponibles(self):
        """
        Retorna las mascotas que NO han sido adoptadas.
        """
        return [m for m in self.__mascotas if not m.adoptado]

    def asignar_adopcion(self, nombre_mascota, adoptante):
        """
        Asigna una adopción a una mascota si está disponible.
        """
        # Buscar la mascota por nombre
        mascota_encontrada = None
        for mascota in self.__mascotas:
            if mascota.nombre == nombre_mascota:
                mascota_encontrada = mascota
                break

        # Manejo de errores
        if mascota_encontrada is None:
            print(f"Error: No existe una mascota con nombre '{nombre_mascota}'.")
            return

        if mascota_encontrada.adoptado:
            print(f"Error: La mascota '{nombre_mascota}' ya fue adoptada.")
            return

        # Asignar adopción
        mascota_encontrada.adoptado = True
        adoptante.agregar_mascota(mascota_encontrada)
        print(f"La mascota '{nombre_mascota}' fue adoptada exitosamente.")
