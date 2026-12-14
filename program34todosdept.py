import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
cursor = connection.cursor()
sql = "select * from dept"
cursor.execute(sql)
for row in cursor:
    print(row)
cursor.close()
connection.close()
print("Fin del programa")