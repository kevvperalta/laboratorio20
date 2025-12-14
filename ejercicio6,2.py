import numpy as np

def normalizar_numpy(lista, modo):

    # 1. Validamos el modo
    if modo not in ["minmax", "zscore", "unit"]:
        print(f"Error: Modo '{modo}' no válido")
        return None
    
    # 2. Validamos la lista
    if not lista:
        print("Error: Lista vacía")
        return []
    
    # 3. Convertir a array de NumPy
    arr = np.array(lista, dtype=float)
    
    try:
        # 4. Aplicar normalización según modo
        if modo == "minmax":
            min_val = np.min(arr)
            max_val = np.max(arr)
            
            if max_val == min_val:
                print("ojo,todos los valores son iguales")
                return [0.0] * len(lista)
            
            resultado = (arr - min_val) / (max_val - min_val)
            
        elif modo == "zscore":
            media = np.mean(arr)
            desviacion = np.std(arr)
            
            if desviacion == 0:
                print("ojo, desviación estándar = 0")
                return [0.0] * len(lista)
            
            resultado = (arr - media) / desviacion
            
        elif modo == "unit":
            norma = np.linalg.norm(arr)
            
            if norma == 0:
                print("ojo, Norma = 0")
                return lista.copy()
            
            resultado = arr / norma
        
        # 5. Convertir a lista normal
        return resultado.tolist()
        
    except Exception as e:
        print(f"Error: {e}")
        return None

# Probamos del código
def main():
    print("EJERCICIO 6 - VERSIÓN CON NUMPY")
    
    # Datos de prueba del ejercicio
    valores = [10, 20, 30]
    print(f"Lista original: {valores}")
    
    # Probar cada modo
    print("\n--- Resultados con NumPy ---")
    
    resultado_minmax = normalizar_numpy(valores, "minmax")
    print(f"minmax:    {resultado_minmax}")
    
    resultado_zscore = normalizar_numpy(valores, "zscore") 
    print(f"zscore:    {resultado_zscore}")
    
    resultado_unit = normalizar_numpy(valores, "unit")
    print(f"unit:      {resultado_unit}")
    
    # Comparar con resultados esperados del ejercicio
    print("\nResultados esperados")
    print("minmax: [0.0, 0.5, 1.0]")
    print("zscore: [-1.224744871391589, 0.0, 1.224744871391589]")
    print("unit:   [0.2672612419124244, 0.5345224838248488, 0.8017837257372732]")
    
    # Prueba adicional
    print("\n--- Prueba con valores iguales ---")
    iguales = [5, 5, 5, 5]
    print(f"Lista: {iguales}")
    
    resultado = normalizar_numpy(iguales, "minmax")
    print(f"minmax: {resultado}")
    
    print("\n--- Prueba modo inválido ---")
    resultado = normalizar_numpy(valores, "invalido")
    print(f"Resultado: {resultado}")

# Ejecutar solo si es el archivo principal
if __name__ == "__main__":
    main()