# CONSULTAS DE ACCIÓN

#Dar de alta con fecha actual al empleado José Escriche Barrera como programador perteneciente al departamento de producción.
#Tendrá un salario base de 70000 pts/mes y no cobrará comisión.
INSERT INTO EMP (EMP_NO, APELLIDO, OFICIO, DIR, FECHA_ALT, SALARIO, COMISION, DEPT_NO)
SELECT MAX(EMP_NO) + 1, 'escriche', 'PROGRAMADOR', NULL, CURDATE(), 70000, 0, 40
FROM EMP;
select * from emp;
DELETE FROM EMP WHERE EMP_NO IN (10000, 7936);

#Se quiere dar de alta un departamento de informática situado en Fuenlabrada (Madrid).
INSERT INTO DEPT (DEPT_NO, DNOMBRE, LOC)
SELECT MAX(DEPT_NO) + 10, 'INFORMATICA MYSQL', 'FUENLABRADA'
FROM DEPT;
select * from dept;

#El departamento de ventas, por motivos peseteros, se traslada a Teruel, realizar dicha modificación.
UPDATE DEPT SET LOC = 'TERUEL' WHERE DNOMBRE LIKE 'VENTAS%';
select * from dept;
#En el departamento anterior (ventas), se dan de alta dos empleados: Julián Romeral y Luis Alonso.
#Su salario base es el menor que cobre un empleado, y cobrarán una comisión del 15% de dicho salario.
INSERT INTO EMP (EMP_NO, APELLIDO, OFICIO, DIR, FECHA_ALT, SALARIO, COMISION, DEPT_NO)
SELECT MAX(EMP_NO) + 1, 'romeral', 'EMPLEADO', NULL, CURDATE(), MIN(SALARIO), MIN(SALARIO) * 0.15, 30
FROM EMP;

INSERT INTO EMP (EMP_NO, APELLIDO, OFICIO, DIR, FECHA_ALT, SALARIO, COMISION, DEPT_NO)
SELECT MAX(EMP_NO) + 1, 'alonso', 'EMPLEADO', NULL, CURDATE(), MIN(SALARIO), MIN(SALARIO) * 0.15, 30
FROM EMP;

select * from emp;

#Modificar la comisión de los empleados de la empresa, de forma que todos tengan un incremento del 10% del salario.
UPDATE emp SET COMISION = IFNULL(COMISION, 0) + (SALARIO * 0.10);
select * from emp;
#Incrementar un 5% el salario de los interinos de la plantilla que trabajen en el turno de noche.
UPDATE PLANTILLA SET SALARIO = SALARIO * 1.05 WHERE FUNCION = 'INTERINO' AND T = 'N';
select * from plantilla;

#Incrementar en 5000 Pts. el salario de los empleados del departamento de ventas y del presidente,
#tomando en cuenta los que se dieron de alta antes que el presidente de la empresa.
UPDATE EMP SET SALARIO = SALARIO + 5000 
WHERE (DEPT_NO = (SELECT DEPT_NO FROM DEPT WHERE DNOMBRE LIKE 'VENTAS%') OR OFICIO = 'PRESIDENTE')
  AND FECHA_ALT < (SELECT FECHA_ALT FROM (SELECT FECHA_ALT FROM EMP WHERE OFICIO = 'PRESIDENTE') AS sub);
select * from emp;
#El empleado Sanchez ha pasado por la derecha a un compañero. Debe cobrar de comisión 12.000 ptas más que el empleado Arroyo
#y su sueldo se ha incrementado un 10% respecto a su compañero.
UPDATE EMP e1 JOIN EMP e2 ON e2.APELLIDO LIKE 'arroyo%'
SET e1.COMISION = IFNULL(e2.COMISION, 0) + 12000,
    e1.SALARIO = e2.SALARIO * 1.10
WHERE e1.APELLIDO LIKE 'sanchez%';

#Se tienen que desplazar cien camas del Hospital SAN CARLOS para un Hospital de Venezuela.
#Actualizar el número de camas del Hospital SAN CARLOS.
UPDATE HOSPITAL SET NUM_CAMA = NUM_CAMA - 100
WHERE NOMBRE LIKE 'SAN CARLOS%';

#Subir el salario y la comisión en 100000 pesetas y veinticinco mil pesetas respectivamente a los empleados
#que se dieron de alta en este año.
UPDATE EMP SET SALARIO = SALARIO + 100000,
    COMISION = IFNULL(COMISION, 0) + 25000
WHERE YEAR(FECHA_ALT) = YEAR(CURDATE());

#Ha llegado un nuevo doctor a la Paz. Su apellido es House y su especialidad es Diagnostico.
#Introducir el siguiente número de doctor disponible.
INSERT INTO DOCTOR (HOSPITAL_COD, DOCTOR_NO, APELLIDO, ESPECIALIDAD)
SELECT (SELECT HOSPITAL_COD FROM HOSPITAL WHERE NOMBRE LIKE '%PAZ%'),
       MAX(DOCTOR_NO) + 1, 'House', 'Diagnostico'
FROM DOCTOR;
select * from doctor;

#Borrar todos los empleados dados de alta entre las fechas 01/01/80 y 31/12/82.
DELETE FROM EMP WHERE FECHA_ALT BETWEEN '1980-01-01' AND '1982-12-31';

#Modificar el salario de los empleados trabajen en la paz y estén destinados a Psiquiatría.
#Subirles el sueldo 20000 Ptas. más que al señor Amigo R.
UPDATE PLANTILLA p1 JOIN PLANTILLA p2 ON p2.APELLIDO LIKE 'AMIGO R%'
SET p1.SALARIO = p2.SALARIO + 20000
WHERE p1.HOSPITAL_COD = (SELECT HOSPITAL_COD FROM HOSPITAL WHERE NOMBRE LIKE '%PAZ%')
  AND p1.SALA_COD IN (SELECT SALA_COD FROM SALA WHERE NOMBRE LIKE '%PSIQUIATRIA%');
select * from plantilla;
#Insertar un empleado con valores null (por ejemplo la comisión o el oficio),
#y después borrarlo buscando como valor dicho valor null creado.
INSERT INTO EMP (EMP_NO, APELLIDO, OFICIO, DIR, FECHA_ALT, SALARIO, COMISION, DEPT_NO)
SELECT MAX(EMP_NO) + 1, 'prueba', NULL, NULL, CURDATE(), 80000, NULL, 10
FROM EMP;

DELETE FROM EMP
WHERE OFICIO IS NULL
  AND COMISION IS NULL;

#Borrar los empleados cuyo nombre de departamento sea producción.
DELETE FROM EMP WHERE DEPT_NO IN (
    SELECT DEPT_NO 
    FROM DEPT 
    WHERE DNOMBRE LIKE 'PRODUCCION%'
);

#Borrar todos los registros de la tabla Emp sin delete.
TRUNCATE TABLE EMP;
#Volver a ejecutar los SCRIPTS de BBDD para dejar la base de datos intacta para el siguiente módulo.