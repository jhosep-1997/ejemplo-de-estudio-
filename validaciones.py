# utils/validaciones.py
# TEMA: Manejo de errores, validación de entradas, try/except

# -------------------------------------------------------------------
# Función: pedir un número entero al usuario de forma segura
# Aplica: try/except, bucle while, tipos de datos (int)
# -------------------------------------------------------------------
def pedir_entero(mensaje, minimo=None, maximo=None):
    """
    Solicita al usuario un número entero, validando el rango si se indica.
    Retorna el número ingresado como int.
    """
    while True:
        try:
            valor = int(input(mensaje))  # Puede lanzar ValueError si no es número

            # Validación de rango con operadores lógicos
            if minimo is not None and valor < minimo:
                print(f"  ⚠ El valor mínimo permitido es {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"  ⚠ El valor máximo permitido es {maximo}.")
                continue

            return valor  # Solo retorna si pasó todas las validaciones

        except ValueError:
            # El usuario escribió texto en lugar de número
            print("  ✗ Entrada inválida. Por favor ingresa un número entero.")


# -------------------------------------------------------------------
# Función: pedir un número flotante al usuario de forma segura
# Aplica: try/except, tipos de datos (float)
# -------------------------------------------------------------------
def pedir_flotante(mensaje, minimo=0.0):
    """
    Solicita un número decimal al usuario.
    Retorna el número como float.
    """
    while True:
        try:
            valor = float(input(mensaje))
            if valor < minimo:
                print(f"  ⚠ El valor debe ser mayor o igual a {minimo}.")
                continue
            return valor
        except ValueError:
            print("  ✗ Entrada inválida. Ingresa un número (ej: 15000.5).")


# -------------------------------------------------------------------
# Función: pedir texto no vacío
# Aplica: validación de cadenas (str), bucle while
# -------------------------------------------------------------------
def pedir_texto(mensaje, max_longitud=50):
    """
    Solicita una cadena de texto al usuario.
    No permite texto vacío ni mayor al límite indicado.
    """
    while True:
        valor = input(mensaje).strip()  # .strip() elimina espacios al inicio/fin

        if not valor:
            print("  ✗ El campo no puede estar vacío.")
        elif len(valor) > max_longitud:
            print(f"  ⚠ Máximo {max_longitud} caracteres permitidos.")
        else:
            return valor


# -------------------------------------------------------------------
# Función: validar si un ID existe en una lista de productos
# Aplica: listas, operadores, condicionales, tipos de datos (bool)
# -------------------------------------------------------------------
def validar_id_producto(id_buscado, lista_productos):
    """
    Verifica si un producto con el ID dado existe en la lista.
    Retorna True o False (bool).
    """
    ids_existentes = [p["id"] for p in lista_productos]  # List comprehension
    return id_buscado in ids_existentes  # Operador 'in', retorna bool


# -------------------------------------------------------------------
# Función: validar opción de menú
# Aplica: operadores lógicos (and, or), condicionales
# -------------------------------------------------------------------
def opcion_valida(opcion, opciones_validas):
    """
    Verifica si la opción ingresada está dentro de las permitidas.
    opciones_validas: lista o tupla de valores aceptados.
    """
    return opcion in opciones_validas  # bool
