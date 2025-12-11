
def generar_matriz_espiral(n):
    # validamos que N sea mayor o igual a 3
    if n < 3:
        print("Errorr,n debe ser mayor o igual a 3")
        return None
    
    # Inicializamos la matriz con ceros
    matriz = [[0 for _ in range(n)] for _ in range(n)]
    
    # Definir límites iniciales
    fila_inicio = 0
    fila_fin = n - 1
    col_inicio = 0
    col_fin = n - 1

    # Contador para llenar la matriz
    contador = 1
    
    # Llenar la matriz en espiral
    while fila_inicio <= fila_fin and col_inicio <= col_fin:
        
        # 1. Llenar fila superior (de izq a derecha)
        for i in range(col_inicio, col_fin + 1):
            matriz[fila_inicio][i] = contador
            contador += 1
        fila_inicio += 1
        
        # 2. Llenar columna derecha (de arriba hacia abajo)
        for i in range(fila_inicio, fila_fin + 1):
            matriz[i][col_fin] = contador
            contador += 1
        col_fin -= 1
        
        # 3. Llenar fila inferior (de derecha a izquierda)
        if fila_inicio <= fila_fin:
            for i in range(col_fin, col_inicio - 1, -1):
                matriz[fila_fin][i] = contador
                contador += 1
            fila_fin -= 1
        
        # 4. Llenar columna izquierda (de abajo hacia arriba)
        if col_inicio <= col_fin:
            for i in range(fila_fin, fila_inicio - 1, -1):
                matriz[i][col_inicio] = contador
                contador += 1
            col_inicio += 1
    
    return matriz

def imprimir_matriz(matriz):
    if matriz is None:
        return
    
    n = len(matriz)
    # Calcular el ancho máximo para formatear
    ancho_max = len(str(n * n)) + 2
    
    print(f"\nMatriz espiral {n}x{n}:")
    print("-" * (n * ancho_max + 3))
    
    for fila in matriz:
        print("|", end="")
        for valor in fila:
            print(f"{valor:>{ancho_max}}", end="")
        print(" |")
    
    print("-" * (n * ancho_max + 3))

def main():
    """Función principal del ejercicio 5"""
    print("GENERADOR DE MATRIZ ESPIRAL")
    
    # Pedir número N
    while True:
        try:
            n = int(input("Ingrese un número N (mayor o igual a 3): "))
            if n >= 3:
                break
            else:
                print("Error: N debe ser mayor o igual a 3")
        except ValueError:
            print("Error: Debe ingresar un número entero")
    
    # Generar la matriz espiral
    matriz_espiral = generar_matriz_espiral(n)
    
    # Mostrar la matriz
    if matriz_espiral:
        imprimir_matriz(matriz_espiral)
        
        # Mostrar secuencia de números
        print(f"\nSecuencia de 1 a {n*n}:")
        for fila in matriz_espiral:
            for valor in fila:
                print(f"{valor:4}", end=" ")
            print()

# Ejecutamos la función principal
if __name__ == "__main__":
    main()