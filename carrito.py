# modelos/carrito.py
# TEMA: Listas, Diccionarios, Operadores aritméticos y lógicos, Funciones

from datos.inventario import CONFIG_TIENDA
from modelos.producto import calcular_precio_con_iva, aplicar_descuento, formatear_precio

# -------------------------------------------------------------------
# El carrito es una LISTA de diccionarios
# Cada item: {"producto": {...}, "cantidad": int}
# -------------------------------------------------------------------

def crear_carrito():
    """Retorna un carrito vacío (lista vacía)."""
    return []


def agregar_al_carrito(carrito, producto, cantidad):
    """
    Agrega un producto al carrito.
    Si ya existe, suma la cantidad.
    Retorna un mensaje indicando el resultado (str).
    """
    max_items = CONFIG_TIENDA["max_items_carrito"]

    # Verificar límite del carrito
    if len(carrito) >= max_items:
        return f"✗ El carrito tiene el máximo de {max_items} items distintos."

    # Verificar stock disponible con operador lógico
    if cantidad <= 0 or cantidad > producto["stock"]:
        return f"✗ Cantidad inválida. Stock disponible: {producto['stock']}"

    # Buscar si el producto ya está en el carrito
    for item in carrito:
        if item["producto"]["id"] == producto["id"]:
            # Ya existe: solo actualizar cantidad
            nueva_cantidad = item["cantidad"] + cantidad
            if nueva_cantidad > producto["stock"]:
                return "✗ No hay suficiente stock para esa cantidad total."
            item["cantidad"] = nueva_cantidad
            return f"✔ Cantidad actualizada: {nueva_cantidad} unidades de '{producto['nombre']}'."

    # No existe: agregar nuevo item al carrito
    carrito.append({
        "producto": producto,
        "cantidad": cantidad
    })
    return f"✔ '{producto['nombre']}' agregado al carrito."


def eliminar_del_carrito(carrito, id_producto):
    """
    Elimina un producto del carrito por su ID.
    Aplica: enumerate, break, operadores de comparación.
    """
    for i, item in enumerate(carrito):
        if item["producto"]["id"] == id_producto:
            nombre = item["producto"]["nombre"]
            carrito.pop(i)  # Eliminar por índice
            return f"✔ '{nombre}' eliminado del carrito."
    return "✗ Producto no encontrado en el carrito."


def calcular_subtotal(carrito):
    """
    Calcula el subtotal sin IVA.
    Aplica: bucle for, operadores aritméticos, acumulador.
    """
    subtotal = 0.0  # float, acumulador
    for item in carrito:
        # precio × cantidad para cada item
        subtotal += item["producto"]["precio"] * item["cantidad"]
    return round(subtotal, 2)


def calcular_total(carrito, porcentaje_descuento=0.0):
    """
    Calcula el total con IVA y descuento opcional.
    Aplica: operadores aritméticos, condicionales, float.

    porcentaje_descuento: valor entre 0.0 y el máximo de CONFIG_TIENDA
    """
    subtotal = calcular_subtotal(carrito)

    # Validar que el descuento no supere el máximo permitido
    descuento_max = CONFIG_TIENDA["descuento_maximo"]
    if porcentaje_descuento > descuento_max:
        porcentaje_descuento = descuento_max  # Aplicar máximo

    # Aplicar descuento al subtotal
    precio_con_descuento = aplicar_descuento(subtotal, porcentaje_descuento)

    # Calcular IVA sobre el precio con descuento
    total_con_iva = calcular_precio_con_iva(precio_con_descuento)

    return {
        "subtotal": subtotal,
        "descuento_pct": porcentaje_descuento,
        "descuento_valor": round(subtotal * porcentaje_descuento, 2),
        "base_iva": precio_con_descuento,
        "iva_valor": round(precio_con_descuento * CONFIG_TIENDA["iva"], 2),
        "total": total_con_iva
    }


def mostrar_carrito(carrito):
    """
    Imprime el contenido del carrito.
    Aplica: for, f-strings, condicional (if/else), operadores.
    """
    if not carrito:  # Lista vacía → falsy en Python
        print("  El carrito está vacío.")
        return

    print("\n  === 🛒 CARRITO DE COMPRAS ===")
    print(f"  {'#':<4} {'Producto':<25} {'Precio unit.':<15} {'Cant.':<6} {'Subtotal'}")
    print("  " + "-" * 65)

    for i, item in enumerate(carrito, start=1):  # enumerate para numerar
        prod = item["producto"]
        subtotal_item = prod["precio"] * item["cantidad"]
        print(f"  {i:<4} {prod['nombre']:<25} {formatear_precio(prod['precio']):<15} "
              f"{item['cantidad']:<6} {formatear_precio(subtotal_item)}")

    print("  " + "-" * 65)
    totales = calcular_total(carrito)
    print(f"  Subtotal:   {formatear_precio(totales['subtotal'])}")
    print(f"  IVA (19%):  {formatear_precio(totales['iva_valor'])}")
    print(f"  TOTAL:      {formatear_precio(totales['total'])}")
