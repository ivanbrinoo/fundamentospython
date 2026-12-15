from oracle46eliminarenfermo import ConexionOracleEnfermos
print("Actualizar apellido del enfermo")
inscripcion = input("Inscripcion del enfermo: ")
apellido = input("Nuevo apellido: ")
conexion = ConexionOracleEnfermos()
respuesta = conexion.updateApellidoEnfermo(inscripcion, apellido)
print(f"Enfermos modificados: {respuesta}")
print("Fin del programa")