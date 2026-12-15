import oracledb

connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")
cursor = connection.cursor()

iddoctor = int(input("ID doctor: "))
apellido = input("Apellido: ")
especialidad = input("Especialidad: ")
salario = int(input("Salario: "))
sql = "select hospital_cod, nombre from hospital"
cursor.execute(sql)
listahospitales = []
for id, nombre in cursor:
    print(f"{id} - {nombre}")
    listahospitales.append(id)
print("Indique el codigo del hospital")
idhospital = int(input())
cursor.close()
cursor = connection.cursor()
sql = "insert into doctor values (:idhospital, :id, :apellido, :especialidad, :salario)"
cursor.execute(sql, (idhospital, iddoctor, apellido, especialidad, salario,) )
registros = cursor.rowcount
connection.commit()
print(f"Se han insertado {registros} registros")
cursor.close()
connection.close()
print("Fin del programa")