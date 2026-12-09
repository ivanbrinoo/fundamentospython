#Seleccionar el apellido, oficio, salario, numero de departamento y su nombre de todos los empleados
#cuyo salario sea mayor de 300000
select emp.apellido as APELLIDO , emp.oficio as OFICIO, emp.salario as SALARIO, emp.dept_no as NUMERO, dept.DNOMBRE as DEPARTAMENTO
from emp
inner join dept
on emp.DEPT_NO = dept.DEPT_NO
where emp.SALARIO > 300000;
#Mostrar todos los nombres de Hospital con sus nombres de salas correspondientes
select distinct hospital.NOMBRE as NOMBREHOSPITAL, sala.nombre as NOMBRESALA
from hospital
inner join sala
on hospital.HOSPITAL_COD = sala.HOSPITAL_COD;
#Calcular cuantos trabajadores de la empresa hay en cada ciudad
select count(emp.APELLIDO) as TRABAJADORES, dept.LOC as CIUDAD
from emp
right join dept
on emp.DEPT_NO = dept.DEPT_NO 
group by dept.DNOMBRE, dept.LOC;
#Visualizar cuantas personas realizan cada oficio en cada departamento mostrando el nombre del departamento
select dept.dnombre AS DEPARTAMENTO, COUNT(emp.emp_no) AS PERSONAS, emp.oficio AS OFICIO
from emp
inner join dept on emp.dept_no = dept.dept_no
group by dept.dnombre, emp.oficio
order by dept.dnombre, emp.oficio;
#Contar cuantas salas hay en cada hospital, mostrando el nombre de las salas y el nombre del hospital.
SELECT 
    COUNT(S.SALA_COD) AS NUMEROSALAS,
    S.NOMBRE AS SALA,
    H.NOMBRE AS HOSPITAL
FROM 
    HOSPITAL H
INNER JOIN 
    SALA S ON H.HOSPITAL_COD = S.HOSPITAL_COD
GROUP BY 
    S.NOMBRE, H.NOMBRE;
#Queremos saber cuántos trabajadores se dieron de alta entre el año 1997 y 1998 y en qué departamento
SELECT COUNT(e.EMP_NO) AS ALTAS, d.DNOMBRE AS DEPARTAMENTO
FROM DEPT d
JOIN EMP e ON d.DEPT_NO = e.DEPT_NO
WHERE EXTRACT(YEAR FROM e.FECHA_ALT) BETWEEN 1997 AND 1998
GROUP BY d.DNOMBRE
ORDER BY d.DNOMBRE;
#Buscar aquellas ciudades con cuatro o más personas trabajando.
SELECT d.LOC AS CIUDAD, COUNT(e.EMP_NO) AS PERSONAS
FROM EMP e
INNER JOIN DEPT d ON e.DEPT_NO = d.DEPT_NO
GROUP BY d.LOC
HAVING COUNT(e.EMP_NO) >= 4
ORDER BY PERSONAS DESC;
#Calcular la media salarial por ciudad.  Mostrar solamente la media para Madrid y Elche.
SELECT 
    d.LOC AS CIUDAD, 
    AVG(e.SALARIO) AS MEDIA_SALARIAL
FROM EMP e
INNER JOIN DEPT d ON e.DEPT_NO = d.DEPT_NO
WHERE d.LOC IN ('MADRID', 'ELCHE')
GROUP BY d.LOC;
#Mostrar los doctores junto con el nombre de hospital en el que ejercen, la dirección y el teléfono del mismo.
SELECT 
    D.APELLIDO, 
    H.NOMBRE, 
    H.DIRECCION, 
    H.TELEFONO
FROM DOCTOR D
INNER JOIN HOSPITAL H ON D.HOSPITAL_COD = H.HOSPITAL_COD;
#Mostrar los nombres de los hospitales junto con el mejor salario de los empleados de la plantilla de cada hospital.
SELECT H.NOMBRE AS HOSPITAL, MAX(P.SALARIO) AS SALARIOMAXIMO
FROM HOSPITAL H
INNER JOIN PLANTILLA P ON H.HOSPITAL_COD = P.HOSPITAL_COD
GROUP BY H.HOSPITAL_COD, H.NOMBRE;
#Visualizar el Apellido, función y
#turno de los empleados de la plantilla junto con el nombre de la sala y el nombre del hospital con el teléfono.
SELECT 
    P.APELLIDO,
    P.FUNCION,
    P.T AS TURNO,
    S.NOMBRE AS SALA,
    H.NOMBRE AS HOSPITAL
FROM PLANTILLA P
INNER JOIN SALA S 
    ON P.HOSPITAL_COD = S.HOSPITAL_COD 
    AND P.SALA_COD = S.SALA_COD
INNER JOIN HOSPITAL H 
    ON P.HOSPITAL_COD = H.HOSPITAL_COD
WHERE P.T = 'T';
#Visualizar el máximo salario, mínimo salario de los Directores dependiendo de la ciudad en la que trabajen.
#Indicar el número total de directores por ciudad.
SELECT 
    COUNT(*) AS DIRECTORES,
    d.LOC AS CIUDAD,
    MAX(e.SALARIO) AS SALARIOMAXIMO,
    MIN(e.SALARIO) AS SALARIOMINIMO
FROM EMP e
INNER JOIN DEPT d ON e.DEPT_NO = d.DEPT_NO
WHERE e.OFICIO = 'DIRECTOR'
GROUP BY d.LOC
ORDER BY MIN(e.SALARIO) ASC;








