from oracle47accionesempleados import ConexionOracleEmpleados  # Cambia 'tu_archivo' por el nombre de tu fichero .py

# Instanciamos la conexión
conexion = ConexionOracleEmpleados()

opcion = -1

while opcion != 0:
    print("\n--- MENÚ EMPLEADOS ---")
    print("1. Modificar salario de empleado")
    print("0. Salir")
    
    opcion = int(input("Seleccione una opción: "))
    
    if opcion == 1:
        emp_no = int(input("Introduzca el número de empleado (EMP_NO): "))
        nuevo_salario = int(input("Introduzca el nuevo salario: "))
        
        registros = conexion.updateSalarioEmpleado(emp_no, nuevo_salario)
        
        if registros > 0:
            print(f"Salario modificado correctamente. Registros afectados: {registros}")
        else:
            print(f"No se encontró ningún empleado con el número {emp_no}.")
            
    elif opcion == 0:
        print("Fin del programa.")
    else:
        print("Opción no válida.")
