# modelos/producto.py
# TEMA: Funciones con parámetros y retorno, funciones lambda, operadores

from datos.inventario import CATEGORIAS, CONFIG_TIENDA

# -------------------------------------------------------------------
# FUNCIÓN LAMBDA: calcular precio con IVA
# Las lambdas son funciones de una sola línea, útiles para operaciones simples
# -------------------------------------------------------------------
calcular_precio_con_iva = lambda precio: round(precio * (1 + CONFIG_TIENDA["iva"]), 2)

# Lambda para aplicar descuento
aplicar_descuento = lambda precio, porcentaje: round(precio * (1 - porcentaje), 2)

# Lambda para formatear precio en pesos colombianos
formatear_precio = lambda precio: f"${precio:,.0f} COP"


# -------------------------------------------------------------------
# Función: buscar producto por ID
# Aplica: funciones, parámetros, retorno, listas, for, condicionales
# -------------------------------------------------------------------
def buscar_por_id(id_producto, lista_productos):
    """
    Busca y retorna el diccionario del producto con el ID dado.
    Retorna None si no se encuentra.
    """
    for producto in lista_productos:
        if producto["id"] == id_producto:
            return producto  # Retorna el diccionario completo
    return None  # No encontrado


# -------------------------------------------------------------------
# Función: filtrar productos disponibles
# Aplica: list comprehension, operadores lógicos (and), bool
# -------------------------------------------------------------------
def filtrar_disponibles(lista_productos):
    """
    Retorna una nueva lista solo con productos disponibles (stock > 0).
    """
    # List comprehension con condición múltiple
    return [p for p in lista_productos if p["disponible"] and p["stock"] > 0]


# -------------------------------------------------------------------
# Función: filtrar por categoría
# Aplica: parámetros con valor por defecto, condicionales, operadores
# -------------------------------------------------------------------
def filtrar_por_categoria(lista_productos, categoria=None):
    """
    Filtra productos por categoría. Si no se indica categoría, retorna todos.
    """
    if categoria is None or categoria == "Todas":
        return lista_productos

    # Comparación de strings (mayúsculas para evitar errores)
    return [p for p in lista_productos if p["categoria"].upper() == categoria.upper()]


# -------------------------------------------------------------------
# Función: ordenar productos por precio
# Aplica: funciones lambda como argumento, parámetros booleanos
# -------------------------------------------------------------------
def ordenar_por_precio(lista_productos, ascendente=True):
    """
    Retorna la lista de productos ordenada por precio.
    ascendente=True → de menor a mayor.
    ascendente=False → de mayor a menor.
    """
    # sorted() recibe una función key (lambda) para saber por qué campo ordenar
    return sorted(lista_productos, key=lambda p: p["precio"], reverse=not ascendente)


# -------------------------------------------------------------------
# Función: mostrar detalle de un producto
# Aplica: f-strings, operadores aritméticos, funciones
# -------------------------------------------------------------------
def mostrar_producto(producto):
    """
    Imprime la información formateada de un producto.
    """
    precio_iva = calcular_precio_con_iva(producto["precio"])
    estado = "✔ Disponible" if producto["disponible"] else "✘ Agotado"

    print(f"""
  ┌─────────────────────────────────────┐
  │ ID:        {producto['id']}
  │ Nombre:    {producto['nombre']}
  │ Categoría: {producto['categoria']}
  │ Precio:    {formatear_precio(producto['precio'])}
  │ + IVA:     {formatear_precio(precio_iva)}
  │ Stock:     {producto['stock']} unidades
  │ Estado:    {estado}
  └─────────────────────────────────────┘""")


# -------------------------------------------------------------------
# Función: agregar nuevo producto a la lista
# Aplica: diccionarios, parámetros, validación básica, listas (append)
# -------------------------------------------------------------------
def agregar_producto(lista_productos, nombre, precio, stock, categoria):
    """
    Crea un nuevo producto y lo agrega a la lista.
    Retorna True si fue exitoso, False si la categoría no es válida.
    """
    # Validar categoría con operador 'in' sobre una tupla
    if categoria not in CATEGORIAS:
        return False

    # Generar nuevo ID: máximo ID actual + 1
    nuevo_id = max(p["id"] for p in lista_productos) + 1

    nuevo_producto = {
        "id": nuevo_id,
        "nombre": nombre,
        "precio": float(precio),     # Asegurar tipo float
        "stock": int(stock),         # Asegurar tipo int
        "categoria": categoria,
        "disponible": int(stock) > 0  # bool: disponible si tiene stock
    }

    lista_productos.append(nuevo_producto)  # Agregar a la lista
    return True
