#Comentario de base de datos
use hospital;
select * from dept;
select DEPT_NO, DNOMBRE, LOC from dept;

#podemos ordenar los datos de la tabla mediante order by
select * from emp order by apellido;
#descendente
select * from emp order by apellido desc;
#ordenar por mas de un campo, por oficio y dentro por apellido
select * from emp order by oficio, apellido;

#quiero mostrar todos los empleados del departamento 10
select * from emp where DEPT_NO=10;
#mostrar los empleados con oficio DIRECTOR
select * from emp where OFICIO='DIRECTOR';
#mostrar los empleados que se dieron de alta despues 1995
select * from emp where FECHA_ALT > '1995/12/31';
#mostrar los empleados que NO son del departamento 10
select * from emp where DEPT_NO <> 10;
#mostrar todos los empleados del departamento 10 con oficio DIRECTOR
select * from emp where DEPT_NO=10 and OFICIO='DIRECTOR';
#mostrar todos los empleados del departamento 10 y del departamento 20
select * from emp where DEPT_NO=10 or DEPT_NO=20;
#mostrar los empleados que NO son del departamento 10
#debemos evitar la negacion
select * from emp where not DEPT_NO=10;
#siempre lo haremos con operadores, es mas eficiente
select * from emp where DEPT_NO <> 10;
#Mostrar los empleados cuyo salario esté entre 162500 y 208000
select * from emp where SALARIO between 162500 and 208000;
#las dos son iguales
select * from emp where SALARIO >= 162500 and SALARIO <= 208000;
#mostrar todos los empleados cuyo departamento sea 10, 20 y 30 y 39 y 77
select * from emp where DEPT_NO=10 or DEPT_NO=20
or DEPT_NO=30 or DEPT_NO=39 or DEPT_NO=77;
#mostrar todos los empleados cuyo departamento sea 10, 20 y 30 y 39 y 77
select * from emp where DEPT_NO in (10, 20, 30, 39, 77);
#mostrar todos los empleados que no estén en los departamentos
#10 y 20
select * from emp where DEPT_NO <> 10 and DEPT_NO <> 20;
#utilizando el operador not in 
select * from emp where DEPT_NO not in (10, 20);
#mostrar todos los empleados cuyo apellido comienza en s
select * from emp where APELLIDO like 's%';
#mostrar todos los empleados cuyo apellido termina en o
select * from emp where APELLIDO like '%yo';
#mostrar todos los empleados que tengan 4 letras en su apellido
select * from emp where APELLIDO like '____';
#mostrar el oficio de los empleados
select distinct OFICIO from emp;

select APELLIDO, SALARIO, COMISION
, SALARIO + COMISION as TOTALSALARIO from emp;
#podemos utilizar cualquier campo de la consulta para ordenar
select APELLIDO, SALARIO, COMISION
, SALARIO + COMISION as TOTALSALARIO from emp order by totalsalario;
#where solamente puede filtrar por los datos de la tabla
select APELLIDO, SALARIO, COMISION
, SALARIO + COMISION as TOTALSALARIO from emp
where SALARIO + COMISION > 280000;
# -------------------------------------------------------------------------------------------------------
#Mostramos todos los datos de los empleados de la tabla EMP
select * from emp;
#Mostramos el apellido, el oficio, salario anual para todos los empleados
select apellido, oficio, salario + comision as salarioanual from emp;
#Mostrar todos los datos de los empleados ordenados por
#departamento y dentro de este por oficio
select * from emp ;
select * from emp order by DEPT_NO and OFICIO;
#Mostrar todas las salas para el hospital 45
select * from hospital where HOSPITAL_COD=45;
#Mostrar todos los enfermos nacidos antes de 1970
select * from enfermo where FECHA_NAC <= '1970/12/30';
#Mostrar los nacidos antes de 1970 ordenados por numero de inscripcion;
#descendente;
select * from enfermo order by FECHA_NAC desc;
#Listar todos los datos de plantilla hospital
#del turno de mañana
select * from plantilla where T='M';
#Visualizar los empleados de la plantilla que tengan
#turno de mañana y cobren entre 200.000 y 225.000
select * from plantilla where T='M' and Salario between 200000 and 225000;
#Visualizar los empleados de la tabla EMP que NO
#se dieron de alta entre el 01/01/1990 y el 12/12/1996
select * from emp where fecha_alt not between '1990/01/01' and '1996/12/12';
#Mostrar los departamentos situados en madrid o barcelona
select * from dept where LOC= 'MADRID' or 'BARCELONA';
#Mostrar empleados con fecha de alta posterior al
#1985/06/01
select * from emp where FECHA_ALT > '1985/06/01';
#Lo mismo que el ultimo ejercicio pero con salario
#entre 150000 y 400000
select * from emp where (FECHA_ALT > '1985/06/01' and SALARIO between 150000 and 400000) or (oficio != 'ANALISTA' and dept_no = 20);
#Mostrar empleados cuyo apellido termine por Z ordenados
#por departamento y antiguedad
select * from emp where APELLIDO like '%z'and DEPT_NO order by 
DEPT_NO and FECHA_ALT  ;
#De los empleados del ejercicio 4 quitar aquellos
#que superen las 200.000 mensuales
select * from emp where apellido like '%Z' and salario <= 200000 order by dept_no, fecha_alt;
select TABLA1.CAMPO1, TABLA2.CAMPO2, TABLA2.CAMPO1, TABLA2.CAMPO2 from TABLA1 inner join TABLA2 on TABLA1.CAMPO_RELACION = TABLA2.CAMPO_RELACION;
#Mostrar el apellido, oficio y nombre de departamento de todos los empleados
