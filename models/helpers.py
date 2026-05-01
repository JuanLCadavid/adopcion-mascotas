
def buscar_mascota(nombre, lista_mascotas):
    """
    Busca una mascota por nombre en una lista de mascotas.
    Retorna la mascota si existe, o None si no se encuentra.
    """
    for mascota in lista_mascotas:
        if mascota.nombre == nombre:
            return mascota
    return None
