# Sistema de Gestión de Inventario

Aplicación de consola desarrollada en Python para administrar el catálogo de productos de un comercio, controlar el stock disponible, calcular métricas estadísticas y almacenar la información de forma permanente en formato JSON.

## Características principales

- **Gestión completa de productos (ABM):** Registro de nuevos artículos, listado completo, búsqueda por código único o categoría, modificación selectiva de campos y eliminación con confirmación previa.
- **Control automático de estado de stock:** Clasificación dinámica de cada producto en *Sin Stock*, *Stock Bajo* o *Stock Normal* según su stock actual y su stock mínimo.
- **Módulo de estadísticas:** Cálculo del total de productos, valor monetario total del inventario, precio promedio, producto más caro, producto con mayor stock, cantidad de artículos sin stock o con stock bajo, distribución por categoría y porcentaje de stock bajo.
- **Validación de entradas:** Control centralizado de textos obligatorios, códigos únicos sin duplicados y valores numéricos positivos o no negativos.
- **Almacenamiento en JSON:** Lectura automática al iniciar el sistema y guardado actualizado en disco ante cada operación.

## Estructura del proyecto

```text
segundo_parcial_prog1/
├── main.py            # Punto de entrada principal del sistema
├── menu.py            # Interfaz por consola y control del menú de opciones
├── productos.py       # Lógica de gestión del catálogo y formato de salida
├── estadisticas.py    # Funciones de cálculo de métricas del inventario
├── validaciones.py    # Validación de datos ingresados por teclado
├── archivos.py        # Lectura y escritura del archivo JSON
└── datos.json         # Archivo de almacenamiento de los productos
```

## Requisitos y ejecución

- **Requisitos:** Python 3.10 o superior (utiliza únicamente la biblioteca estándar `json`, sin dependencias externas).
- **Ejecución:**

```bash
python main.py
```

## Estructura de datos

El inventario se gestiona en memoria mediante un diccionario anidado cuya clave principal es el código único del producto en mayúsculas:

```json
{
    "P001": {
        "nombre": "Mouse inalámbrico",
        "categoria": "Periféricos",
        "precio": 15000.0,
        "stock": 8,
        "stock_minimo": 3,
        "proveedor": "Logitech"
    }
}
```