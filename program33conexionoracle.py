import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
print("Conectados a Oracle")
sql = "select * FROM dept"
cursor = connection.cursor()
cursor.execute(sql)
# Dibujamos la primera fila
row = cursor.fetchone()
print(row)
# Dibujamos la segunda fila
row = cursor.fetchone()
print(row)
cursor.close()
connection.close()
print("Fin del programa")