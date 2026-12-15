import oracledb
connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
cursor = connection.cursor()
sql = """
SELECT DISTINCT TURNO,
CASE TURNO
	WHEN 'T' THEN 'TARDE'
	WHEN 'M' THEN 'MAÑANA'
	ELSE 'NOCHE'
END AS VALOR
FROM plantilla
"""
cursor.execute(sql)
listaturnos = []
contador = 1
for row in cursor:
    listaturnos.append(row[0])
    print(f"{contador} - {row[1]}")
    contador += 1
cursor.close()
print("Seleccione una opcion: ")
opcion = int(input())
turno = listaturnos[opcion - 1]
sql = "select apellido from plantilla where turno=:turno"
cursor = connection.cursor()
cursor.execute(sql, (turno, ))
for row in cursor:
    print(f"{row[0]}")
cursor.close()
connection.close()
print("Fin del programa")