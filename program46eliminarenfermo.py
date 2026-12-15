from oracle46eliminarenfermo import ConexionOracleEnfermos
print("Probando clases de Oracle")

inscripcion = int(input("Inscripcion del enfermo a eliminar: "))
conexion = ConexionOracleEnfermos()
respuesta = conexion.eliminarEnfermo(inscripcion)
print(f"Enfermos eliminados: {respuesta}")
print("Fin del programa")