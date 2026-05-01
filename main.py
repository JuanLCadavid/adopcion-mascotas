from models.mascota import Mascota
from models.persona import Adoptante
from models.refugio import Refugio


def mostrar_menu():
    print("\n--- MENÚ REFUGIO DE MASCOTAS ---")
    print("1. Listar mascotas disponibles")
    print("2. Adoptar una mascota")
    print("3. Ver mascotas adoptadas")
    print("4. Salir")


def main():
    # Crear el refugio
    refugio = Refugio()

    # Registrar 3 mascotas de ejemplo
    refugio.registrar_mascota(Mascota("Max", "Perro"))
    refugio.registrar_mascota(Mascota("Luna", "Gato"))
    refugio.registrar_mascota(Mascota("Rocky", "Conejo"))

    # Crear adoptante
    adoptante = Adoptante("Juan",21)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mascotas_disponibles = refugio.listar_disponibles()
            if not mascotas_disponibles:
                print("No hay mascotas disponibles para adopción.")
            else:
                print("\nMascotas disponibles:")
                for mascota in mascotas_disponibles:
                    print(f"- {mascota.nombre} ({mascota.tipo})")

        elif opcion == "2":
            nombre = input("Ingrese el nombre de la mascota a adoptar: ")
            refugio.asignar_adopcion(nombre, adoptante)

        elif opcion == "3":
            if not adoptante.mascotas:
                print("Aún no has adoptado mascotas.")
            else:
                print("\nMascotas adoptadas:")
                for mascota in adoptante.mascotas:
                    print(f"- {mascota.nombre} ({mascota.tipo})")

        elif opcion == "4":
            print("Gracias por usar el sistema de adopción.")
            break

        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()