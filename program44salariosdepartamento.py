import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
cursor = connection.cursor()
sql = "select * from DEPT"
cursor.execute(sql)
incremento = int(input("Introduzca el incremento: "))
listaids = []
contador = 1
for id, nombre, localidad in cursor:
    listaids.append(id)
    print(f"{contador} - {nombre} - {localidad}")
    contador += 1
print("Seleccione una opcion: ")
opcion = int(input())
cursor.close()
sql = "update emp set salario=salario+:incemento where dept_no=:id"
iddept = listaids[opcion - 1]
cursor = connection.cursor()
cursor.execute(sql, (incremento, iddept,))
registros = cursor.rowcount
print(f"Empleados afectados: {registros}")
connection.commit()
cursor.close()
connection.close()
print("Fin del programa")