import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
data = input("introduzca un ID a eliminar: ")
cursor = connection.cursor()
sql = f"delete from enfermo where INSCRIPCION={data}"
cursor.execute(sql)
registros = cursor.rowcount
print(f"Se han eliminado {registros} registros")
connection.commit
cursor.close()
connection.close()
print("Fin del programa")