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
    print(f"Salario modificado correctamente. Registros afectados: {registros}")

elif opcion == 2:
    emp_no = int(input("Introduzca el número de empleado (EMP_NO) a eliminar: "))
    registros = conexion.eliminarEmpleado(emp_no)
    print(f"Empleado eliminado correctamente. Registros afectados: {registros}")
    

elif opcion == 3:
    dept_no = int(input("Introduzca el número de departamento (10, 20, 30, 40 o 400): "))
    nuevo_salario = int(input("Introduzca el nuevo salario: "))
    registros = conexion.updateSalarioDepartamento(dept_no, nuevo_salario)
    print(f"Salarios actualizados. Empleados afectados: {registros}")
    


