# =====================================================================
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema Elegido: Problema 5 - Registro de Horas Laborales
# Estudiante: Ever Antonio Tangarife Hernández
# =====================================================================

# 1. FUNCIÓN DE LÓGICA DE NEGOCIO
def calcular_y_clasificar_jornada(recurso):
    """
    Recibe la fila de un recurso, calcula la suma de sus horas
    y clasifica su jornada según la regla de las 40 horas.
    """
    nombre = recurso[0]
    horas_dias = recurso[1:]
    total_horas = sum(horas_dias)
    
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
        
    return nombre, total_horas, clasificacion


# 2. FUNCIONES DE INTERFAZ Y MOSTRADO
def mostrar_informe_completo(matriz):
    """Muestra la tabla con el procesamiento de todos los empleados."""
    print("\n" + "="*55)
    print(f"{'N°':<3} | {'RECURSO':<18} | {'HORAS TOTALES':<14} | {'CLASIFICACIÓN'}")
    print("-" * 55)
    
    for i in range(len(matriz)):
        nom, total, clase = calcular_y_clasificar_jornada(matriz[i])
        print(f"{i+1:<3} | {nom:<18} | {total:^14} | {clase}")
    print("="*55 + "\n")


def consultar_un_recurso(matriz):
    """Permite seleccionar y ver detalladamente a una sola persona."""
    print("\n--- CONSULTAR EMPLEADO ---")
    for i in range(len(matriz)):
        print(f"{i+1}. {matriz[i][0]}")
        
    try:
        opcion = int(input("Seleccione el número del empleado a consultar: ")) - 1
        if 0 <= opcion < len(matriz):
            recurso = matriz[opcion]
            nom, total, clase = calcular_y_clasificar_jornada(recurso)
            print(f"\n📌 Detalles de: {nom}")
            print(f"-> Horas por día (L a V): {recurso[1:]}")
            print(f"-> Total acumulado: {total} horas")
            print(f"-> Estado de Jornada: {clase}")
        else:
            print("❌ Número de empleado no válido.")
    except ValueError:
        print("❌ Por favor, ingrese un número válido.")


def modificar_horas_recurso(matriz):
    """Permite interactuar con el código cambiando las horas de un empleado."""
    print("\n--- MODIFICAR HORAS DE TRABAJO ---")
    for i in range(len(matriz)):
        print(f"{i+1}. {matriz[i][0]}")
        
    try:
        opcion = int(input("Seleccione el número del empleado a modificar: ")) - 1
        if 0 <= opcion < len(matriz):
            print(f"\nModificando horas de {matriz[opcion][0]}:")
            dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
            
            for d in range(len(dias)):
                nueva_hora = float(input(f"  Ingrese horas para el {dias[d]}: "))
                matriz[opcion][d+1] = nueva_hora
                
            print("\n✅ ¡Horas actualizadas con éxito!")
        else:
            print("❌ Opción inválida.")
    except ValueError:
        print("❌ Entrada inválida. Asegúrese de ingresar números.")


# 3. MÓDULO PRINCIPAL / MENÚ DE CONTROL
def main():
    matriz_horas = [
        ["Juan Pérez", 8, 8, 8, 8, 8],       
        ["Ana Gómez", 8, 7, 8, 6, 8],        
        ["Carlos Mendoza", 9, 9, 10, 9, 8],  
        ["Luisa Restrepo", 8, 8, 8, 8, 8]    
    ]
    
    while True:
        print("\n=== SISTEMA DE GESTIÓN DE HORAS (UNAD) ===")
        print("1. Mostrar informe general de todos los empleados")
        print("2. Consultar un empleado específico")
        print("3. Modificar las horas de un empleado")
        print("4. Salir del programa")
        
        opcion = input("Seleccione una opción (1-4): ")
        
        if opcion == "1":
            mostrar_informe_completo(matriz_horas)
        elif opcion == "2":
            consultar_un_recurso(matriz_horas)
        elif opcion == "3":
            modificar_horas_recurso(matriz_horas)
        elif opcion == "4":
            print("\n¡Gracias por usar el sistema! Saliendo...")
            break
        else:
            print("❌ Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()