def contar_total_productos(inventario: dict) -> int:
    """1. Devuelve la cantidad total de productos registrados."""
    return len(inventario)


def calcular_valor_total_inventario(inventario: dict) -> float:
    """2. Calcula la suma de (precio * stock) de todos los productos."""
    valor_total: float = 0.0
    for producto in inventario.values():
        valor_total += producto["precio"] * producto["stock"]
    return valor_total


def calcular_precio_promedio(inventario: dict) -> float:
    """3. Calcula el precio promedio de los productos reutilizando contar_total_productos."""
    total: int = contar_total_productos(inventario)
    if total == 0:
        return 0.0

    suma_precios: float = 0.0
    for producto in inventario.values():
        suma_precios += producto["precio"]
    return suma_precios / total


def obtener_producto_mas_caro(inventario: dict) -> tuple:
    """4. Devuelve una tupla (codigo, producto) con el precio más alto, o None si está vacío."""
    if contar_total_productos(inventario) == 0:
        return None

    codigo_caro: str | None = None
    producto_caro: dict | None = None

    for codigo, producto in inventario.items():
        if producto_caro is None or producto["precio"] > producto_caro["precio"]:
            codigo_caro = codigo
            producto_caro = producto

    return (codigo_caro, producto_caro)


def obtener_producto_mayor_stock(inventario: dict) -> tuple:
    """5. Devuelve una tupla (codigo, producto) con la mayor cantidad de stock, o None si está vacío."""
    if contar_total_productos(inventario) == 0:
        return None

    codigo_mayor: str | None = None
    producto_mayor: dict | None = None

    for codigo, producto in inventario.items():
        if producto_mayor is None or producto["stock"] > producto_mayor["stock"]:
            codigo_mayor = codigo
            producto_mayor = producto

    return (codigo_mayor, producto_mayor)


def contar_productos_sin_stock(inventario: dict) -> int:
    """6. Cuenta cuántos productos tienen stock igual a cero."""
    cantidad: int = 0
    for producto in inventario.values():
        if producto["stock"] == 0:
            cantidad += 1
    return cantidad


def contar_productos_stock_bajo(inventario: dict) -> int:
    """7. Cuenta cuántos productos tienen stock menor o igual al stock mínimo."""
    cantidad: int = 0
    for producto in inventario.values():
        if producto["stock"] <= producto["stock_minimo"]:
            cantidad += 1
    return cantidad


def contar_productos_por_categoria(inventario: dict) -> dict:
    """8. Devuelve un diccionario donde cada clave es una categoría y su valor la cantidad de productos."""
    conteo: dict = {}
    for producto in inventario.values():
        categoria: str = producto["categoria"]
        if categoria in conteo:
            conteo[categoria] += 1
        else:
            conteo[categoria] = 1
    return conteo


def calcular_porcentaje_stock_bajo(inventario: dict) -> float:
    """9. Calcula el porcentaje de productos con stock bajo respecto del total,
    reutilizando contar_total_productos y contar_productos_stock_bajo.
    """
    total: int = contar_total_productos(inventario)
    if total == 0:
        return 0.0

    con_stock_bajo: int = contar_productos_stock_bajo(inventario)
    return (con_stock_bajo / total) * 100