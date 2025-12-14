def mostrar_menu():
    print("\n MENÚ DE OPCIONES")
    print("1. Agregar estudiante")
    print("2. Mostrar todos los estudiantes")
    print("3. Mostrar estudiante con mejor promedio")
    print("4. Buscar estudiante por nombre")
    print("5. Eliminar estudiante por nombre")
    print("6. Salir")
    return input("Seleccione una opción (1-6): ")

def agregar_estudiante(estudiantes):
    """Agrega un nuevo estudiante al registro"""
    print("\n--- AGREGAR ESTUDIANTE ---")
    
    nombre = input("Nombre del estudiante: ").strip()
    
    # Validamos la edad
    while True:
        try:
            edad = int(input("Edad del estudiante: "))
            if edad > 0:
                break
            else:
                print("La edad debe ser mayor a 0")
        except ValueError:
            print("ingrese un número válido")
    
    # Validamos el promedio
    while True:
        try:
            promedio = float(input("Promedio del estudiante (entre 0-20): "))
            if 0 <= promedio <= 20:
                break
            else:
                print("El promedio debe estar entre 0 y 20")
        except ValueError:
            print("ingrese un número válido")
    
    # Creamos diccionario del estudiante
    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "promedio": promedio
    }
    
    # Agregamos a la lista
    estudiantes.append(estudiante)
    print(f" Estudiante '{nombre}' agregado exitosamente")
    return estudiantes

def mostrar_estudiantes(estudiantes):
    print("\n--- LISTA DE ESTUDIANTES --")
    
    if not estudiantes:
        print("No hay estudiantes registrados")
        return
    
    print(f"Total de estudiantes: {len(estudiantes)}")
    print("-" * 40)
    
    for i, estudiante in enumerate(estudiantes, 1):
        print(f"{i}. Nombre: {estudiante['nombre']}")
        print(f"   Edad: {estudiante['edad']} años")
        print(f"   Promedio: {estudiante['promedio']:.2f}")
        print()

def mejor_promedio(estudiantes):
    print("\n--- MEJOR PROMEDIO --")
    
    if not estudiantes:
        print("No hay estudiantes registrados")
        return
    
    # Encontramos el mejor promedio
    mejor = max(estudiantes, key=lambda x: x["promedio"])
    
    print(f"Estudiante con mejor promedio:")
    print(f"Nombre: {mejor['nombre']}")
    print(f"Edad: {mejor['edad']} años")
    print(f"Promedio: {mejor['promedio']:.2f}")

def buscar_estudiante(estudiantes):
    print("\n--- BUSCAR ESTUDIANTE ---")
    
    if not estudiantes:
        print("No hay estudiantes registrados")
        return
    
    nombre_buscar = input("Ingrese el nombre a buscar: ").strip().lower()
    
    # Buscamos coincidencias
    encontrados = []
    for estudiante in estudiantes:
        if nombre_buscar in estudiante["nombre"].lower():
            encontrados.append(estudiante)
    
    # Mostrar resultados
    if encontrados:
        print(f"\nSe encontraron {len(encontrados)} estudiante(s):")
        for i, estudiante in enumerate(encontrados, 1):
            print(f"{i}. {estudiante['nombre']} - {estudiante['edad']} años - Promedio: {estudiante['promedio']:.2f}")
    else:
        print(f"No se encontró ningún estudiante con nombre '{nombre_buscar}'")

def eliminar_estudiante(estudiantes):
    print("\n--- ELIMINAR ESTUDIANTE---")
    
    if not estudiantes:
        print("No hay estudiantes registrados")
        return estudiantes
    
    nombre_eliminar = input("Ingrese el nombre del estudiante a eliminar: ").strip()
    
    # Buscamos estudiante
    encontrado = False
    nueva_lista = []
    
    for estudiante in estudiantes:
        if estudiante["nombre"].lower() == nombre_eliminar.lower():
            encontrado = True
            print(f" Estudiante '{estudiante['nombre']}' eliminado")
        else:
            nueva_lista.append(estudiante)
    
    if not encontrado:
        print(f" No se encontró al estudiante '{nombre_eliminar}'")
        return estudiantes
    
    return nueva_lista

def main():
    print("REGISTRO DE ESTUDIANTES")
    
    # Lista para almacenar estudiantes
    estudiantes = []
    
    while True:
        opcion = mostrar_menu()
        
        if opcion == "1":
            estudiantes = agregar_estudiante(estudiantes)
            
        elif opcion == "2":
            mostrar_estudiantes(estudiantes)
            
        elif opcion == "3":
            mejor_promedio(estudiantes)
            
        elif opcion == "4":
            buscar_estudiante(estudiantes)
            
        elif opcion == "5":
            estudiantes = eliminar_estudiante(estudiantes)
            
        elif opcion == "6":
            print("\n¡Gracias por usar el sistema!")
            print(f"Total de estudiantes registrados: {len(estudiantes)}")
            break
            
        else:
            print("\n✗ Opción no válida. Por favor, seleccione 1-6")
        
        input("\nPresione Enter para continuar...")

# Ejecutamos el programa
if __name__ == "__main__":
    main()