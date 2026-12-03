
import json

NOMBRE_ARCHIVO: str = "datos.json"


def cargar_inventario(ruta_archivo: str = NOMBRE_ARCHIVO) -> dict:
    """Carga los productos desde un archivo JSON y devuelve un diccionario.
    Si el archivo no existe o está vacío, devuelve un diccionario vacío.
    """
    inventario: dict = {}
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
            if isinstance(datos, dict):
                inventario = datos
    except FileNotFoundError:
        inventario = {}
    except json.JSONDecodeError:
        inventario = {}
    return inventario


def guardar_inventario(inventario: dict, ruta_archivo: str = NOMBRE_ARCHIVO) -> None:
    """Guarda el diccionario completo del inventario en el archivo JSON."""
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        json.dump(inventario, archivo, indent=4, ensure_ascii=False)