import oracledb

connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")

incremento = int(input("Introduzca el incremento: "))
oficio = input("Introduce el oficio: ").upper()

cursor = connection.cursor()

# 1. Actualizamos los salarios
sql_update = "UPDATE EMP SET SALARIO = SALARIO + :parametro1 WHERE UPPER(OFICIO) = :parametro2"
cursor.execute(sql_update, [incremento, oficio])

connection.commit()

print(f"Se ha actualizado el salario de {cursor.rowcount} empleado(s).\n")

# 2. Consultamos y mostramos los datos actualizados
if cursor.rowcount > 0:
    sql_select = "SELECT APELLIDO, SALARIO, OFICIO FROM EMP WHERE UPPER(OFICIO) = :parametro"
    cursor.execute(sql_select, [oficio])
    
    for apellido, salario, oficio_emp in cursor:
        print(f"Apellido: {apellido} | Nuevo Salario: {salario} | Oficio: {oficio_emp}")

cursor.close()
connection.close()
