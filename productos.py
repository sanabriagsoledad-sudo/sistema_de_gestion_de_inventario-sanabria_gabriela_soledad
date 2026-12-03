
from archivos import guardar_inventario
from validaciones import (
    leer_texto_no_vacio,
    leer_codigo_nuevo,
    leer_flotante_positivo,
    leer_entero_no_negativo,
    confirmar_accion,
)

# Tupla inmutable con los estados posibles del stock
ESTADOS_STOCK: tuple = ("Sin Stock", "Stock Bajo", "Stock Normal")


def determinar_estado_stock(stock: int, stock_minimo: int) -> str:
    """Devuelve el estado del producto según su stock actual y su stock mínimo."""
    if stock == 0:
        return ESTADOS_STOCK[0]
    elif stock <= stock_minimo:
        return ESTADOS_STOCK[1]
    else:
        return ESTADOS_STOCK[2]


def formatear_precio(precio: float) -> str:
    """Formatea un valor numérico al estilo moneda con separador de miles."""
    entero: int = int(precio)
    decimal: int = round((precio - entero) * 100)
    texto_entero: str = f"{entero:,}".replace(",", ".")
    if decimal == 0:
        return f"${texto_entero}"
    return f"${texto_entero},{decimal:02d}"


def mostrar_detalle_producto(codigo: str, producto: dict) -> None:
    """Imprime en pantalla la ficha completa de un producto con el formato requerido."""
    estado: str = determinar_estado_stock(producto["stock"], producto["stock_minimo"])
    print("-" * 40)
    print(f"Código: {codigo}")
    print(f"Nombre: {producto['nombre']}")
    print(f"Categoría: {producto['categoria']}")
    print(f"Precio: {formatear_precio(producto['precio'])}")
    print(f"Stock: {producto['stock']}")
    print(f"Stock mínimo: {producto['stock_minimo']}")
    print(f"Proveedor: {producto['proveedor']}")
    print(f"Estado: {estado}")


def registrar_producto(inventario: dict) -> None:
    """Solicita los datos validados de un nuevo producto, lo agrega y guarda en JSON."""
    print("\n--- REGISTRAR NUEVO PRODUCTO ---")
    codigo: str = leer_codigo_nuevo(inventario)
    nombre: str = leer_texto_no_vacio("Ingrese el nombre del producto: ")
    categoria: str = leer_texto_no_vacio("Ingrese la categoría: ")
    precio: float = leer_flotante_positivo("Ingrese el precio: ")
    stock: int = leer_entero_no_negativo("Ingrese el stock disponible: ")
    stock_minimo: int = leer_entero_no_negativo("Ingrese el stock mínimo: ")
    proveedor: str = leer_texto_no_vacio("Ingrese el nombre del proveedor: ")

    inventario[codigo] = {
        "nombre": nombre,
        "categoria": categoria,
        "precio": precio,
        "stock": stock,
        "stock_minimo": stock_minimo,
        "proveedor": proveedor,
    }

    guardar_inventario(inventario)
    print(f"\nProducto '{nombre}' ({codigo}) registrado correctamente.")


def listar_productos(inventario: dict) -> None:
    """Muestra todos los productos registrados en el inventario."""
    print("\n--- LISTADO DE PRODUCTOS ---")
    if len(inventario) == 0:
        print("No hay productos registrados en el inventario.")
        return

    for codigo, datos in inventario.items():
        mostrar_detalle_producto(codigo, datos)
    print("-" * 40)


def buscar_producto_por_codigo(inventario: dict) -> None:
    """Busca un producto por su código único y muestra su ficha si existe."""
    print("\n--- BUSCAR PRODUCTO POR CÓDIGO ---")
    if len(inventario) == 0:
        print("El inventario está vacío.")
        return

    codigo: str = leer_texto_no_vacio("Ingrese el código del producto a buscar: ").upper()
    if codigo in inventario:
        mostrar_detalle_producto(codigo, inventario[codigo])
        print("-" * 40)
    else:
        print(f"No se encontró ningún producto con el código '{codigo}'.")


def buscar_productos_por_categoria(inventario: dict) -> None:
    """Filtra y muestra todos los productos que pertenecen a una categoría ingresada."""
    print("\n--- BUSCAR PRODUCTOS POR CATEGORÍA ---")
    if len(inventario) == 0:
        print("El inventario está vacío.")
        return

    categorias_unicas: set = set()
    for datos in inventario.values():
        categorias_unicas.add(datos["categoria"])

    lista_categorias: list = list(categorias_unicas)
    print("Categorías disponibles:", ", ".join(lista_categorias))

    categoria_buscada: str = leer_texto_no_vacio("Ingrese la categoría a consultar: ").lower()
    encontrados: int = 0

    for codigo, datos in inventario.items():
        if datos["categoria"].lower() == categoria_buscada:
            mostrar_detalle_producto(codigo, datos)
            encontrados += 1

    if encontrados == 0:
        print(f"No existen productos registrados para la categoría '{categoria_buscada}'.")
    else:
        print("-" * 40)
        print(f"Total encontrados en la categoría: {encontrados}")


def modificar_producto(inventario: dict) -> None:
    """Permite modificar uno o varios campos validados de un producto existente."""
    print("\n--- MODIFICAR PRODUCTO ---")
    if len(inventario) == 0:
        print("El inventario está vacío.")
        return

    codigo: str = leer_texto_no_vacio("Ingrese el código del producto a modificar: ").upper()
    if codigo not in inventario:
        print(f"No se encontró ningún producto con el código '{codigo}'.")
        return

    producto: dict = inventario[codigo]
    modificado: bool = False
    continuar: bool = True

    while continuar:
        mostrar_detalle_producto(codigo, producto)
        print("-" * 40)
        print("¿Qué campo desea modificar?")
        print("1. Nombre")
        print("2. Categoría")
        print("3. Precio")
        print("4. Stock disponible")
        print("5. Stock mínimo")
        print("6. Proveedor")
        print("0. Finalizar modificación")

        opcion: str = input("Seleccione una opción: ").strip()

        if opcion == "1":
            producto["nombre"] = leer_texto_no_vacio("Nuevo nombre: ")
            modificado = True
        elif opcion == "2":
            producto["categoria"] = leer_texto_no_vacio("Nueva categoría: ")
            modificado = True
        elif opcion == "3":
            producto["precio"] = leer_flotante_positivo("Nuevo precio: ")
            modificado = True
        elif opcion == "4":
            producto["stock"] = leer_entero_no_negativo("Nuevo stock disponible: ")
            modificado = True
        elif opcion == "5":
            producto["stock_minimo"] = leer_entero_no_negativo("Nuevo stock mínimo: ")
            modificado = True
        elif opcion == "6":
            producto["proveedor"] = leer_texto_no_vacio("Nuevo proveedor: ")
            modificado = True
        elif opcion == "0":
            continuar = False
        else:
            print("Opción inválida. Intente nuevamente.")

    if modificado:
        guardar_inventario(inventario)
        print(f"Los cambios del producto '{codigo}' se guardaron en el archivo.")
    else:
        print("No se realizaron modificaciones.")


def eliminar_producto(inventario: dict) -> None:
    """Solicita confirmación al usuario y elimina un producto por su código."""
    print("\n--- ELIMINAR PRODUCTO ---")
    if len(inventario) == 0:
        print("El inventario está vacío.")
        return

    codigo: str = leer_texto_no_vacio("Ingrese el código del producto a eliminar: ").upper()
    if codigo not in inventario:
        print(f"No se encontró ningún producto con el código '{codigo}'.")
        return

    mostrar_detalle_producto(codigo, inventario[codigo])
    print("-" * 40)

    if confirmar_accion(f"¿Está seguro de que desea eliminar el producto '{codigo}'? (S/N): "):
        eliminado: dict = inventario.pop(codigo)
        guardar_inventario(inventario)
        print(f"El producto '{eliminado['nombre']}' ({codigo}) fue eliminado correctamente.")
    else:
        print("Operación cancelada. El producto no fue eliminado.")