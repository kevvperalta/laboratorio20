
def calcular_impuestos_progresivos():

    print("CALCULADORA DE IMPUESTOS PROGRESIVOS")
    
    # Solicitar ingreso mensual
    ingreso_mensual =float(input("Ingrese el ingreso mensual: "))
    
    # Calcular ingreso anual: 12 meses + 2 agui.
    # 2 aguinaldos = 2 * ingreso_mensual
    ingreso_anual = (12 * ingreso_mensual) + (2 * ingreso_mensual)
    print(f"\nIngreso mensual: ${ingreso_mensual:.2f}")
    print(f"Ingreso anual (14 sueldos): ${ingreso_anual:.2f}")
    
    # Definir tramos impositivos: (límite_superior, tasa)S
    tramos = [
        (20000, 0.00),    # 0-20000: 0%
        (50000, 0.10),    # 20001-50000: 10%
        (100000, 0.20),   # 50001-100000: 20%
        (float('inf'), 0.30)  # >100000: 30%
    ]
    
    # Variables para cálculos
    impuestos_por_tramo = []
    ingreso_restante = ingreso_anual
    limite_anterior = 0
    total_impuestos = 0
    
    print("\nCALCULO POR TRAMOS")
    
    # Calcular impuestos por cada tramo
    for i, (limite_superior, tasa) in enumerate(tramos):
        if ingreso_restante <= 0:
            break
            
        # Calcular el monto que cae en este tramo
        if ingreso_anual > limite_anterior:
            monto_en_tramo = min(ingreso_restante, limite_superior - limite_anterior)
            if monto_en_tramo > 0:
                impuesto_tramo = monto_en_tramo * tasa
                impuestos_por_tramo.append((monto_en_tramo, tasa * 100, impuesto_tramo))
                total_impuestos += impuesto_tramo
                ingreso_restante -= monto_en_tramo
        
        limite_anterior = limite_superior
    
    # Resultados
    for i, (monto, tasa_porcentaje, impuesto) in enumerate(impuestos_por_tramo):
        print(f"Tramo {i+1}: ${monto:.2f} × {tasa_porcentaje:.0f}% = ${impuesto:.2f}")
    
    # Calcular tasa real
    if ingreso_anual > 0:
        tasa_efectiva = (total_impuestos / ingreso_anual) * 100
    else:
        tasa_efectiva = 0
    
    # resumen final
    print("\nRESUMEN")
    print(f"Total de impuestos a pagar: ${total_impuestos:.2f}")
    print(f"Tasa efectiva real: {tasa_efectiva:.2f}%")
    print(f"Ingreso después de impuestos: ${ingreso_anual - total_impuestos:.2f}")
    
    return total_impuestos, tasa_efectiva

# Ejecutamos la funcion
if __name__ == "__main__":
    calcular_impuestos_progresivos()