/*STAGING TABLE*/
create table candidate_staging(s_no TEXT,name TEXT,gender TEXT,address TEXT,ph_no TEXT);

select*from candidate_staging;

/*HISTORY TABLE*/
create table candidate_history(s_no integer,name varchar(20),gender varchar(10),address varchar(20),ph_no bigint);

insert into candidate_history(s_no,name,gender,address,ph_no)
select s_no::integer,name,gender,address,ph_no::bigint from candidate_staging;

select*from candidate_history;