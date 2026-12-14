import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
data = input("Introduce la inscripcion del paciente: ")
cursor = connection.cursor()
sql = f"select * from enfermo where INSCRIPCION={data}"
cursor.execute(sql)
row = cursor.fetchone()
if (not row):
    print ("No existe el paciente")
else:
    print (f"Nombre: {row[1]}, Apellido: {row[2]}")
cursor.close()
connection.close()
print("Fin del programa")