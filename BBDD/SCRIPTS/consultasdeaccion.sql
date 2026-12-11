select * from dept;
insert into dept values(50, 'INFORMATICA', 'ALCOBENDAS');
#Crear un nuevo departamento con id 60 en toledo
insert into dept (DEPT_NO, LOC) values (60, 'TOLEDO');
select * from dept;
#Creamos una tabla a partir de un select
create table deptnuevos select * from dept;
select * from deptnuevos;
insert into deptnuevos select * from dept;
#Quiero insertar un nuevo departamento en gijon de rrhh (NO FUNCIONA EN MYSQL)
insert into dept values (select max(DEPT_NO) + 1 from dept), 'RRHH', 'GIJON');
#Eliminar los departamentos de la tabla dept
delete from dept where DEPT_NO in (50,60);
select * from dept;
#Eliminar todos los departamentos que se encuentren en Murciaº
delete from emp where DEPT_NO=(select DEPT_NO from dept where LOC='MURCIA');
select * from dept;
#Subir los salarios de los empleados del departamento 10 en 1.
update emp set SALARIO=SALARIO + 1 where DEPT_NO=10;
select * from emp;
update emp set=SALARIO=(select SALARIO from emp where apellido='sala MYSQL') where apellido='arroyo MYSQL';

