/*staging table*/
create table staging_table(name TEXT,age TEXT,ph_no TEXT);

insert into staging_table values ('zerubba',20,9025681631);
insert into staging_table values ('sathis',50,9629620560);
insert into staging_table values ('selin',48,9159325642);
insert into staging_table values ('seraphin',17,1234567890);

select*from staging_table;

/*history table*/
create table history_table(name varchar(20),age integer,ph_no bigint);

insert into history_table(name,age,ph_no)
select name,age::integer,ph_no::bigint from staging_table;

select*from history_table;

/*procedure*/
CREATE PROCEDURE proc()
LANGUAGE 'plpgsql'
AS $BODY$
DECLARE
BEGIN
	
insert into history_table(name,age,ph_no)
select name,age::integer,ph_no::bigint from staging_table;

END;
$BODY$;

call proc()
