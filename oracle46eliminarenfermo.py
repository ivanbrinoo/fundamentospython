import oracledb

class ConexionOracleEnfermos:
    def __init__(self):
        self.connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")

    def eliminarEnfermo(self, inscripcion):
        sql = "delete from enfermo where inscripcion =:dato"
        cursor = self.connection.cursor()
        cursor.execute(sql, (inscripcion, ))
        self.connection.commit()
        registros = cursor.rowcount
        cursor.close()
        return registros

    def updateApellidoEnfermo(self, inscripcion, apellido):
        sql = "update enfermo set apellido =:apellido where INSCRIPCION=:inscripcion"
        cursor = self.connection.cursor()
        cursor.execute(sql, (apellido, inscripcion))
        self.connection.commit()
        registros = cursor.rowcount
        cursor.close()
        return registros