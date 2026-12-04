from archivos import cargar_inventario, guardar_inventario
from menu import ejecutar_menu


def main() -> None:
    """Punto de entrada principal de la aplicación."""
    inventario: dict = cargar_inventario()
    print(f"Inventario cargado correctamente ({len(inventario)} productos).")
    ejecutar_menu(inventario)
    guardar_inventario(inventario)
    print("Programa finalizado.")


if __name__ == "__main__":
    main()