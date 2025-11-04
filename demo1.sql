/*create table*/
create table demo1( name varchar(10), age integer, email_id varchar(25), phone_no bigint);

/*inserting values to table*/
insert into demo1 values('zerubba',20,'zerubba.s@gmail.com',9025681631);
insert into demo1 values('sathis',50,'sathisrajive@gmail.com',9566116959);
insert into demo1 values('selin',48,'selin@gmail.com',9159325642);

/*display table*/
select*from demo1;

/*date and time*/
select now()