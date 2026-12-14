import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
iddept = int(input("Introduzca el ID del Departamento: "))
cursor = connection.cursor()
sql = f"select * from emp where DEPT_NO=:param1"
cursor.execute(sql, (iddept,))
for row in cursor:
    print(f"ID: {row[1]} - Oficio: {row[2]} - Salario: {row[5]}")
cursor.close()
connection.close()
print("Fin del programa")