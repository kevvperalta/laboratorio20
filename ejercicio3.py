
def calcular_salario():
    """
    Calcula salario bruto, descuentos totales y salario neto según la fórmula:
    """
    # Solicitar datos 
    print("CÁLCULO DE SALARIO NETO")
    
    # Ingresa datos
    salario_base = float(input("Ingrese el salario base: "))
    horas_extras = float(input("Ingrese las horas extras trabajadas: "))
    pago_hora_extra = float(input("Ingrese el pago por hora extra: "))
    bono = float(input("Ingrese el bono (si no tiene, ingrese el 0): "))
    
    # Porcentajes de descuento 
    afp = float(input("Ingrese el porcentaje de descuento AFP (solo el numero)"))
    salud = float(input("Ingrese el porcentaje de descuento salud (solo el numero):"))
    
    # Calculo de salario bruto (sin descuentos)
    salario_bruto = salario_base + (horas_extras * pago_hora_extra) + bono
    
    # Calculo de descuentos
    descuento_afp = salario_base * (afp / 100)
    descuento_salud =salario_base * (salud / 100)
    descuentos_totales = descuento_afp + descuento_salud
    
    # Calculo de salario neto
    salario_neto = salario_bruto - descuentos_totales
    
    # Resultados
    print("\nRESULTADOS")
    print(f"Salario bruto (sin descuentos): ${salario_bruto:.2f}")
    print(f"Descuento AFP ({afp}%): ${descuento_afp:.2f}")
    print(f"Descuento salud ({salud}%): ${descuento_salud:.2f}")
    print(f"Descuentos totales: ${descuentos_totales:.2f}")
    print(f"Salario neto: ${salario_neto:.2f}")
    
    return salario_bruto, descuentos_totales, salario_neto

# Ejecutamos la funcion
if __name__ == "__main__":
    calcular_salario()