import math

def normalizar(lista, modo):
    # Validar modo
    modos_validos = ["minmax", "zscore", "unit"]
    if modo not in modos_validos:
        print(f"Error: Modo '{modo}' no válido. Use: {modos_validos}")
        return None
    
    if not lista:
        print("Error: Lista vacía")
        return []
    
    # Creamos copia para no modificar la original
    resultado = []
    
    try:
        if modo == "minmax":
            # min-max
            min_val = min(lista)
            max_val = max(lista)
            
            # Evitar división por cero
            if max_val - min_val == 0:
                print("OJO: max - min = 0, todos los valores serán 0")
                return [0.0] * len(lista)
            
            for x in lista:
                valor = (x - min_val) / (max_val - min_val)
                resultado.append(valor)
                
        elif modo == "zscore":
            # Normalización z-score
            # Calcular media
            media = sum(lista) / len(lista)
            
            # Calcular desviación estándar
            suma_cuadrados = sum((x - media) ** 2 for x in lista)
            desviacion = math.sqrt(suma_cuadrados / len(lista))
            
            # Evitar división por cero
            if desviacion == 0:
                print(" desviación estándar = 0, todos los valores serán 0")
                return [0.0] * len(lista)
            
            for x in lista:
                valor = (x - media) / desviacion
                resultado.append(valor)
                
        elif modo == "unit":
            suma_cuadrados = sum(x ** 2 for x in lista)
            norma = math.sqrt(suma_cuadrados)
            
            # Evitar división por cero
            if norma == 0:
                print("}la norma = 0, no se puede normalizar")
                return lista.copy()
            
            for x in lista:
                valor = x / norma
                resultado.append(valor)
    
    except Exception as e:
        print(f"Error en normalización: {e}")
        return None
    
    return resultado

# Pruebas con el ejemplo dado
print("EJERCICIO 6 - VERSIÓN SIN LIBRERIAS")

valores = [10, 20, 30]
print(f"\nLista original: {valores}")

# Probamos cada modo
modos = ["minmax", "zscore", "unit"]
for modo in modos:
    resultado = normalizar(valores, modo)
    print(f"\nModo '{modo}': {resultado}")

# Pruebas adicionales
print("\nPRUEBAS ADICIONALES")

# Lista con valores iguales (para probar la división por cero)
lista_iguales = [5, 5, 5, 5]
print(f"\nLista con valores iguales: {lista_iguales}")
for modo in modos:
    resultado = normalizar(lista_iguales, modo)
    print(f"Modo '{modo}': {resultado}")

# Lista vacía
lista_vacia = []
print(f"\nLista vacía: {lista_vacia}")
resultado = normalizar(lista_vacia, "minmax")
print(f"Resultado: {resultado}")

# Modo inválido
print(f"\nPrueba con modo inválido:")
resultado = normalizar(valores, "invalido")
print(f"Resultado: {resultado}")