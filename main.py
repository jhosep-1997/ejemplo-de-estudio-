# main.py
# TEMA: Estructuras de control, bucles while, condicionales if/elif/else, break
# Punto de entrada del programa — ejecutar con: python main.py

import copy  # Para copiar el inventario sin modificar el original

from datos.inventario import PRODUCTOS_INICIALES, CATEGORIAS, CONFIG_TIENDA
from modelos.producto import (
    buscar_por_id, filtrar_disponibles, mostrar_producto,
    agregar_producto, formatear_precio
)
from modelos.carrito import (
    crear_carrito, agregar_al_carrito, eliminar_del_carrito, mostrar_carrito
)
from utils.validaciones import pedir_entero, pedir_texto, pedir_flotante, validar_id_producto
from utils.reportes import reporte_inventario, reporte_por_categoria, top_productos_baratos, resumen_compra


# -------------------------------------------------------------------
# Funciones de menú
# -------------------------------------------------------------------

def mostrar_menu_principal():
    """Imprime el menú principal de la aplicación."""
    nombre = CONFIG_TIENDA["nombre"]
    print(f"""
  ╔══════════════════════════════════════╗
  ║     🛒 {nombre:<30}║
  ╠══════════════════════════════════════╣
  ║  1. Ver catálogo de productos        ║
  ║  2. Buscar producto por ID           ║
  ║  3. Agregar producto al carrito      ║
  ║  4. Ver y gestionar carrito          ║
  ║  5. Agregar nuevo producto           ║
  ║  6. Reportes                         ║
  ║  0. Salir                            ║
  ╚══════════════════════════════════════╝""")


def menu_catalogo(inventario):
    """
    Submenú: ver catálogo con filtros.
    Aplica: while, condicionales if/elif/else, listas, for.
    """
    while True:
        print("\n  — CATÁLOGO —")
        print("  1. Ver todos los productos")
        print("  2. Ver solo disponibles")
        print("  3. Filtrar por categoría")
        print("  0. Volver")

        opcion = pedir_entero("  Opción: ", minimo=0, maximo=3)

        if opcion == 0:
            break  # Salir del submenú

        elif opcion == 1:
            print(f"\n  Total en inventario: {len(inventario)} productos")
            for p in inventario:
                mostrar_producto(p)

        elif opcion == 2:
            disponibles = filtrar_disponibles(inventario)
            print(f"\n  Productos disponibles: {len(disponibles)}")
            for p in disponibles:
                mostrar_producto(p)

        elif opcion == 3:
            # Mostrar categorías disponibles (tupla)
            print("\n  Categorías disponibles:")
            for i, cat in enumerate(CATEGORIAS, start=1):
                print(f"   {i}. {cat}")

            idx = pedir_entero("  Selecciona categoría (número): ", minimo=1, maximo=len(CATEGORIAS))
            categoria_elegida = CATEGORIAS[idx - 1]  # Acceso por índice en tupla

            # Filtrar manualmente con for
            encontrados = [p for p in inventario if p["categoria"] == categoria_elegida]
            print(f"\n  Productos en '{categoria_elegida}': {len(encontrados)}")
            for p in encontrados:
                mostrar_producto(p)


def menu_carrito(inventario, carrito):
    """
    Submenú: gestión del carrito.
    Aplica: while, if/elif/else, break, continue.
    """
    while True:
        print("\n  — CARRITO —")
        print("  1. Ver carrito")
        print("  2. Eliminar producto del carrito")
        print("  3. Finalizar compra")
        print("  4. Vaciar carrito")
        print("  0. Volver")

        opcion = pedir_entero("  Opción: ", minimo=0, maximo=4)

        if opcion == 0:
            break

        elif opcion == 1:
            mostrar_carrito(carrito)

        elif opcion == 2:
            if not carrito:
                print("  El carrito está vacío.")
                continue  # Volver al inicio del while sin romperlo

            mostrar_carrito(carrito)
            id_eliminar = pedir_entero("  ID del producto a eliminar: ", minimo=1)
            mensaje = eliminar_del_carrito(carrito, id_eliminar)
            print(f"  {mensaje}")

        elif opcion == 3:
            if not carrito:
                print("  ✗ El carrito está vacío. Agrega productos primero.")
                continue

            # Preguntar descuento
            desc_max = CONFIG_TIENDA["descuento_maximo"] * 100
            print(f"  ¿Aplicar descuento? (0 a {desc_max:.0f}%, ingresa 0 si no hay)")
            pct = pedir_flotante("  Descuento (%): ", minimo=0.0)
            pct_decimal = pct / 100  # Convertir porcentaje a decimal

            resumen_compra(carrito, pct_decimal)

            # Actualizar stock al confirmar compra
            confirmacion = input("\n  ¿Confirmar compra? (s/n): ").strip().lower()
            if confirmacion == "s":
                for item in carrito:
                    id_p = item["producto"]["id"]
                    prod_real = buscar_por_id(id_p, inventario)
                    if prod_real:
                        prod_real["stock"] -= item["cantidad"]
                        prod_real["disponible"] = prod_real["stock"] > 0
                carrito.clear()  # Vaciar lista
                print("  ✔ Compra realizada exitosamente.")
                break
            else:
                print("  Compra cancelada.")

        elif opcion == 4:
            carrito.clear()
            print("  ✔ Carrito vaciado.")


def agregar_al_carrito_flujo(inventario, carrito):
    """
    Flujo para seleccionar un producto y agregarlo al carrito.
    Aplica: funciones, validación, condicionales.
    """
    disponibles = filtrar_disponibles(inventario)
    if not disponibles:
        print("  ✗ No hay productos disponibles.")
        return

    print("\n  Productos disponibles:")
    for p in disponibles:
        print(f"   ID {p['id']:>2}: {p['nombre']:<25} {formatear_precio(p['precio'])} (Stock: {p['stock']})")

    id_sel = pedir_entero("  ID del producto: ", minimo=1)

    if not validar_id_producto(id_sel, disponibles):
        print("  ✗ ID no válido o producto no disponible.")
        return

    producto = buscar_por_id(id_sel, inventario)
    cantidad = pedir_entero(f"  Cantidad (máx {producto['stock']}): ", minimo=1, maximo=producto["stock"])

    mensaje = agregar_al_carrito(carrito, producto, cantidad)
    print(f"  {mensaje}")


def menu_nuevo_producto(inventario):
    """
    Flujo para registrar un nuevo producto.
    Aplica: funciones, validación, tuplas, operadores.
    """
    print("\n  — AGREGAR NUEVO PRODUCTO —")
    nombre = pedir_texto("  Nombre del producto: ")
    precio = pedir_flotante("  Precio (sin IVA): ", minimo=1.0)
    stock = pedir_entero("  Stock inicial: ", minimo=0)

    # Mostrar categorías disponibles (iteración sobre tupla)
    print("  Categorías:")
    for i, c in enumerate(CATEGORIAS, start=1):
        print(f"   {i}. {c}")

    idx = pedir_entero("  Selecciona categoría: ", minimo=1, maximo=len(CATEGORIAS))
    categoria = CATEGORIAS[idx - 1]

    exito = agregar_producto(inventario, nombre, precio, stock, categoria)

    if exito:
        print(f"  ✔ Producto '{nombre}' agregado con éxito.")
    else:
        print("  ✗ Error al agregar el producto.")


def menu_reportes(inventario, carrito):
    """Submenú de reportes."""
    while True:
        print("\n  — REPORTES —")
        print("  1. Reporte completo de inventario")
        print("  2. Reporte por categoría")
        print("  3. Top 3 productos más económicos")
        print("  0. Volver")

        opcion = pedir_entero("  Opción: ", minimo=0, maximo=3)

        if opcion == 0:
            break
        elif opcion == 1:
            reporte_inventario(inventario)
        elif opcion == 2:
            reporte_por_categoria(inventario)
        elif opcion == 3:
            top_productos_baratos(inventario, top=3)


# -------------------------------------------------------------------
# FUNCIÓN PRINCIPAL
# Aplica: while True, if/elif/else, break, importaciones, modularidad
# -------------------------------------------------------------------
def main():
    """Función principal que controla el flujo del programa."""

    # Copiar inventario para no modificar los datos originales del módulo
    inventario = copy.deepcopy(PRODUCTOS_INICIALES)
    carrito = crear_carrito()

    print("\n  ¡Bienvenido al sistema de tienda!")

    # Bucle principal del programa
    while True:
        mostrar_menu_principal()
        opcion = pedir_entero("  Selecciona una opción: ", minimo=0, maximo=6)

        if opcion == 0:
            print("\n  👋 ¡Hasta luego!\n")
            break  # Termina el bucle y el programa

        elif opcion == 1:
            menu_catalogo(inventario)

        elif opcion == 2:
            id_buscar = pedir_entero("  Ingresa el ID del producto: ", minimo=1)
            producto = buscar_por_id(id_buscar, inventario)
            if producto:
                mostrar_producto(producto)
            else:
                print(f"  ✗ No se encontró ningún producto con ID {id_buscar}.")

        elif opcion == 3:
            agregar_al_carrito_flujo(inventario, carrito)

        elif opcion == 4:
            menu_carrito(inventario, carrito)

        elif opcion == 5:
            menu_nuevo_producto(inventario)

        elif opcion == 6:
            menu_reportes(inventario, carrito)


# -------------------------------------------------------------------
# Punto de entrada: solo ejecuta main() si se corre directamente
# (no cuando se importa como módulo)
# -------------------------------------------------------------------
if __name__ == "__main__":
    main()
