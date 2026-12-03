
def leer_texto_no_vacio(mensaje: str) -> str:
    """Solicita una cadena de texto y repite hasta que no esté vacía."""
    while True:
        texto: str = input(mensaje).strip()
        if len(texto) > 0:
            return texto
        print("Error: el campo no puede quedar vacío. Intente nuevamente.")


def leer_codigo_nuevo(inventario: dict) -> str:
    """Solicita un código único en mayúsculas y verifica que no exista en el inventario."""
    while True:
        codigo: str = leer_texto_no_vacio("Ingrese el código único del producto: ").upper()
        if codigo not in inventario:
            return codigo
        print(f"Error: ya existe un producto con el código '{codigo}'. Ingrese otro.")


def leer_flotante_positivo(mensaje: str) -> float:
    """Solicita un número decimal mayor a cero validando caracteres sin usar excepciones."""
    while True:
        entrada: str = input(mensaje).strip().replace(",", ".")
        if len(entrada) > 0:
            puntos: int = 0
            es_valido: bool = True
            for caracter in entrada:
                if caracter == ".":
                    puntos += 1
                elif caracter < "0" or caracter > "9":
                    es_valido = False
                    break

            if es_valido and puntos <= 1 and entrada != ".":
                valor: float = float(entrada)
                if valor > 0:
                    return valor

        print("Error: ingrese un número válido mayor a 0.")


def leer_entero_no_negativo(mensaje: str) -> int:
    """Solicita un número entero mayor o igual a cero."""
    while True:
        entrada: str = input(mensaje).strip()
        if entrada.isdigit():
            return int(entrada)
        print("Error: ingrese un número entero válido (0 o mayor).")


def confirmar_accion(mensaje: str) -> bool:
    """Solicita confirmación S/N y devuelve True para 'S' o False para 'N'."""
    while True:
        respuesta: str = input(mensaje).strip().upper()
        if respuesta == "S":
            return True
        elif respuesta == "N":
            return False
        print("Error: responda únicamente con 'S' (Sí) o 'N' (No).")