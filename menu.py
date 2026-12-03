
from productos import (
    registrar_producto,
    listar_productos,
    buscar_producto_por_codigo,
    buscar_productos_por_categoria,
    modificar_producto,
    eliminar_producto,
    formatear_precio,
)
from estadisticas import (
    contar_total_productos,
    calcular_valor_total_inventario,
    calcular_precio_promedio,
    obtener_producto_mas_caro,
    obtener_producto_mayor_stock,
    contar_productos_sin_stock,
    contar_productos_stock_bajo,
    contar_productos_por_categoria,
    calcular_porcentaje_stock_bajo,
)


def mostrar_opciones_menu() -> None:
    """Imprime en consola las opciones disponibles del sistema."""
    print("\n" + "=" * 45)
    print("      SISTEMA DE GESTIÓN DE INVENTARIO")
    print("=" * 45)
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto por código")
    print("4. Buscar productos por categoría")
    print("5. Modificar producto")
    print("6. Eliminar producto")
    print("7. Mostrar estadísticas")
    print("0. Salir")
    print("=" * 45)


def mostrar_reporte_estadisticas(inventario: dict) -> None:
    """Obtiene los resultados de estadisticas.py y los muestra de forma ordenada."""
    print("\n--- ESTADÍSTICAS DEL INVENTARIO ---")
    total: int = contar_total_productos(inventario)

    if total == 0:
        print("No hay productos cargados para calcular estadísticas.")
        return

    valor_total: float = calcular_valor_total_inventario(inventario)
    precio_promedio: float = calcular_precio_promedio(inventario)
    mas_caro: tuple | None = obtener_producto_mas_caro(inventario)
    mayor_stock: tuple | None = obtener_producto_mayor_stock(inventario)
    sin_stock: int = contar_productos_sin_stock(inventario)
    stock_bajo: int = contar_productos_stock_bajo(inventario)
    por_categoria: dict = contar_productos_por_categoria(inventario)
    porcentaje_bajo: float = calcular_porcentaje_stock_bajo(inventario)

    print(f"1. Cantidad total de productos: {total}")
    print(f"2. Valor total del inventario: {formatear_precio(valor_total)}")
    print(f"3. Precio promedio de productos: {formatear_precio(precio_promedio)}")

    if mas_caro is not None:
        codigo_caro, datos_caro = mas_caro
        print(
            f"4. Producto más caro: {datos_caro['nombre']} ({codigo_caro}) - "
            f"{formatear_precio(datos_caro['precio'])}"
        )

    if mayor_stock is not None:
        codigo_stock, datos_stock = mayor_stock
        print(
            f"5. Producto con mayor stock: {datos_stock['nombre']} ({codigo_stock}) - "
            f"{datos_stock['stock']} unidades"
        )

    print(f"6. Productos sin stock: {sin_stock}")
    print(f"7. Productos con stock bajo: {stock_bajo}")
    print("8. Cantidad de productos por categoría:")
    for categoria, cantidad in por_categoria.items():
        print(f"   - {categoria}: {cantidad}")
    print(f"9. Porcentaje de productos con stock bajo: {porcentaje_bajo:.2f}%")
    print("-" * 45)


def ejecutar_menu(inventario: dict) -> None:
    """Controla el bucle principal de interacción con el usuario."""
    continuar: bool = True
    while continuar:
        mostrar_opciones_menu()
        opcion: str = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_producto(inventario)
        elif opcion == "2":
            listar_productos(inventario)
        elif opcion == "3":
            buscar_producto_por_codigo(inventario)
        elif opcion == "4":
            buscar_productos_por_categoria(inventario)
        elif opcion == "5":
            modificar_producto(inventario)
        elif opcion == "6":
            eliminar_producto(inventario)
        elif opcion == "7":
            mostrar_reporte_estadisticas(inventario)
        elif opcion == "0":
            print("\nGuardando estado final y saliendo del sistema...")
            continuar = False
        else:
            print("Opción inválida. Por favor, seleccione un número del 0 al 7.")