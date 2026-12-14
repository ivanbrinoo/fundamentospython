import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
data = input("introduzca un ID de Departamento: ")
cursor = connection.cursor()
sql = f"select * from dept where DEPT_NO={data}"
cursor.execute(sql)
row = cursor.fetchone()
if (not row):
    print("No existe el departamento")
else:
    print(f"Nombre: {row[1]}, Localidad: {row[2]}")
cursor.close()
connection.close()
print("Fin del programa")