# datos/inventario.py
# TEMA: Listas, Tuplas, Diccionarios y Tipos de datos

# -------------------------------------------------------------------
# TUPLA: datos fijos que no deben cambiar (categorías del negocio)
# Las tuplas son inmutables: no se pueden agregar ni eliminar elementos
# -------------------------------------------------------------------
CATEGORIAS = ("Electrónica", "Ropa", "Alimentos", "Hogar", "Deportes")

# -------------------------------------------------------------------
# LISTA DE DICCIONARIOS: inventario de productos
# Cada producto es un diccionario con sus atributos
# -------------------------------------------------------------------
PRODUCTOS_INICIALES = [
    {
        "id": 1,
        "nombre": "Audífonos Bluetooth",
        "precio": 85000.0,      # float
        "stock": 15,            # int
        "categoria": "Electrónica",
        "disponible": True      # bool
    },
    {
        "id": 2,
        "nombre": "Camiseta Deportiva",
        "precio": 35000.0,
        "stock": 30,
        "categoria": "Ropa",
        "disponible": True
    },
    {
        "id": 3,
        "nombre": "Arroz 1kg",
        "precio": 5500.0,
        "stock": 100,
        "categoria": "Alimentos",
        "disponible": True
    },
    {
        "id": 4,
        "nombre": "Lámpara LED",
        "precio": 42000.0,
        "stock": 0,
        "categoria": "Hogar",
        "disponible": False     # Sin stock
    },
    {
        "id": 5,
        "nombre": "Balón de Fútbol",
        "precio": 60000.0,
        "stock": 8,
        "categoria": "Deportes",
        "disponible": True
    },
]

# -------------------------------------------------------------------
# DICCIONARIO: configuración general de la tienda
# Clave (str) → Valor (distintos tipos)
# -------------------------------------------------------------------
CONFIG_TIENDA = {
    "nombre": "TiendaRiwi",       # str
    "descuento_maximo": 0.30,     # float (30%)
    "iva": 0.19,                  # float (19%)
    "moneda": "COP",              # str
    "max_items_carrito": 10       # int
}
