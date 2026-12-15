import oracledb

class ConexionOracleEmpleados:
    def __init__(self):
        self.connection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")

    def updateSalarioEmpleado(self, emp_no, salario):
        sql = "update emp set salario = :salario where EMP_NO = :emp_no"
        cursor = self.connection.cursor()
        cursor.execute(sql, (salario, emp_no))
        self.connection.commit()
        registros = cursor.rowcount
        cursor.close()
        return registros
    
    def eliminarEmpleado(self, emp_no):
        sql = "delete from emp where EMP_NO = :dato"
        cursor = self.connection.cursor()
        cursor.execute(sql, (emp_no, ))
        self.connection.commit()
        registros = cursor.rowcount
        cursor.close()
        return registros
    
    def updateSalarioDepartamento(self, dept_no, salario):
        sql = "update emp set salario = :salario where DEPT_NO = :dept_no"
        cursor = self.connection.cursor()
        cursor.execute(sql, (salario, dept_no))
        self.connection.commit()
        registros = cursor.rowcount
        cursor.close()
        return registros
