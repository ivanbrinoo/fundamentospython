from oracle47accionesempleados import ConexionOracleEmpleados

conexion = ConexionOracleEmpleados()

print("\n--- MENÚ EMPLEADOS ---")
print("1. Modificar salario de empleado")
print("2. Eliminar empleado")
print("3. Modificar salario por departamento")

opcion = int(input("Seleccione una opción: "))

if opcion == 1:
    emp_no = int(input("Introduzca el número de empleado (EMP_NO): "))
    nuevo_salario = int(input("Introduzca el nuevo salario: "))
    registros = conexion.updateSalarioEmpleado(emp_no, nuevo_salario)
    
    if registros > 0:
        print(f"Salario modificado correctamente. Registros afectados: {registros}")
    else:
        print(f"No se encontró ningún empleado con el número {emp_no}.")

elif opcion == 2:
    emp_no = int(input("Introduzca el número de empleado (EMP_NO) a eliminar: "))
    registros = conexion.eliminarEmpleado(emp_no)
    
    if registros > 0:
        print(f"Empleado eliminado correctamente. Registros afectados: {registros}")
    else:
        print(f"No se encontró ningún empleado con el número {emp_no}.")

elif opcion == 3:
    dept_no = int(input("Introduzca el número de departamento (10, 20, 30, 40 o 400): "))
    nuevo_salario = int(input("Introduzca el nuevo salario: "))
    registros = conexion.updateSalarioDepartamento(dept_no, nuevo_salario)
    
    if registros > 0:
        print(f"Salarios actualizados. Empleados afectados: {registros}")
    else:
        print(f"No hay empleados en el departamento {dept_no} o el departamento no existe.")


