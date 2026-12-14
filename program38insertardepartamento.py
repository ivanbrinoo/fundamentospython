import oracledb

connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")

numerodepto = int(input("Introduzca el número de departamento: "))
nombredepto = input("Introduzca el nombre del departamento: ")
locdepto = input("Introduzca la localidad: ")

cursor = connection.cursor()

# Recomendado: usar :1, :2, :3 en lugar de f-strings para evitar errores si un texto lleva comillas
sql = "INSERT INTO dept VALUES (:1, :2, :3)"
cursor.execute(sql, (numerodepto, nombredepto, locdepto))

# Guardamos los cambios en Oracle
connection.commit()

# Imprimimos directamente los datos insertados (sin usar 'for usuario in cursor')
print(f"Departamento insertado -> Número: {numerodepto}, Nombre: {nombredepto}, Localidad: {locdepto}")

cursor.close()
connection.close()
print("Fin del programa")
