import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
data = input("introduzca un ID a eliminar: ")
cursor = connection.cursor()
sql = f"delete from enfermo where INSCRIPCION={data}"
cursor.execute(sql)
registros = cursor.rowcount
print(f"Se han eliminado {registros} registros")
connection.commit()
cursor.close()
#Queremos mostrar los enfermos
sql = "select * from enfermo"
# Recuperamos el cursor de la misma variable
cursor = connection.cursor()
# Ejecutamos la nueva consulta
cursor.execute(sql)

for enfermo in cursor:
    print(f"Inscripcion: {enfermo[0]}, Apellido: {enfermo[1]}")
cursor.close()
connection.close()
print("Fin del programa")