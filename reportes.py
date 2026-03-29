# utils/reportes.py
# TEMA: Bucles (for, while), break/continue, funciones, formato de salida

from modelos.producto import formatear_precio, filtrar_disponibles, ordenar_por_precio
from modelos.carrito import calcular_total


def reporte_inventario(lista_productos):
    """
    Muestra un resumen completo del inventario.
    Aplica: for, continue, acumuladores, condicionales, f-strings.
    """
    print("\n  ╔══════════════════════════════════════╗")
    print("  ║       REPORTE DE INVENTARIO          ║")
    print("  ╚══════════════════════════════════════╝")

    total_productos = 0     # int: contador
    valor_total = 0.0       # float: acumulador monetario
    agotados = 0            # int: contador de agotados

    for producto in lista_productos:
        total_productos += 1

        # Saltar productos sin nombre (dato corrupto) con continue
        if not producto.get("nombre"):
            continue

        if producto["stock"] == 0:
            agotados += 1
            estado = "AGOTADO ✘"
        else:
            estado = f"{producto['stock']} uds  ✔"
            # Solo sumar al valor si tiene stock
            valor_total += producto["precio"] * producto["stock"]

        print(f"  [{producto['id']:>2}] {producto['nombre']:<25} "
              f"{formatear_precio(producto['precio']):<15} {estado}")

    # Resumen al final del reporte
    print("  " + "─" * 55)
    print(f"  Total de productos: {total_productos}")
    print(f"  Productos agotados: {agotados}")
    print(f"  Valor en inventario: {formatear_precio(valor_total)}")


def reporte_por_categoria(lista_productos):
    """
    Agrupa y muestra productos por categoría.
    Aplica: diccionarios como agrupador, for anidado, operadores.
    """
    # Construir diccionario: categoria → lista de productos
    grupos = {}
    for producto in lista_productos:
        cat = producto["categoria"]
        if cat not in grupos:
            grupos[cat] = []         # Inicializar lista vacía
        grupos[cat].append(producto)

    print("\n  ╔══════════════════════════════════════╗")
    print("  ║       REPORTE POR CATEGORÍA          ║")
    print("  ╚══════════════════════════════════════╝")

    # Iterar sobre el diccionario: .items() retorna (clave, valor)
    for categoria, productos in grupos.items():
        print(f"\n  📦 {categoria} ({len(productos)} productos):")
        for p in productos:
            disponibilidad = "✔" if p["disponible"] else "✘"
            print(f"     {disponibilidad} {p['nombre']} — {formatear_precio(p['precio'])}")


def top_productos_baratos(lista_productos, top=3):
    """
    Muestra los N productos más económicos disponibles.
    Aplica: ordenar_por_precio (lambda), slicing de listas, for, parámetro con default.
    """
    disponibles = filtrar_disponibles(lista_productos)
    ordenados = ordenar_por_precio(disponibles, ascendente=True)
    top_lista = ordenados[:top]  # Slicing: primeros 'top' elementos

    print(f"\n  🏷️  TOP {top} PRODUCTOS MÁS ECONÓMICOS")
    print("  " + "─" * 40)

    for i, producto in enumerate(top_lista, start=1):
        print(f"  {i}. {producto['nombre']:<25} {formatear_precio(producto['precio'])}")


def resumen_compra(carrito, porcentaje_descuento=0.0):
    """
    Muestra el resumen final de una compra.
    Aplica: diccionarios, operadores aritméticos, condicionales.
    """
    if not carrito:
        print("  ✗ No hay productos en el carrito para generar resumen.")
        return

    totales = calcular_total(carrito, porcentaje_descuento)

    print("\n  ╔══════════════════════════════════════╗")
    print("  ║          RESUMEN DE COMPRA           ║")
    print("  ╚══════════════════════════════════════╝")
    print(f"  Subtotal:             {formatear_precio(totales['subtotal'])}")

    # Mostrar descuento solo si aplica (operador lógico)
    if totales["descuento_pct"] > 0:
        print(f"  Descuento ({totales['descuento_pct']*100:.0f}%):      "
              f"-{formatear_precio(totales['descuento_valor'])}")

    print(f"  Base gravable:        {formatear_precio(totales['base_iva'])}")
    print(f"  IVA (19%):            {formatear_precio(totales['iva_valor'])}")
    print("  " + "─" * 40)
    print(f"  TOTAL A PAGAR:        {formatear_precio(totales['total'])}")
    print("  " + "─" * 40)
    print("  ✔ ¡Gracias por tu compra!")
