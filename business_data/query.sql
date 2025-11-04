/*STAGING TABLE*/
create table business_staging(LOCATION TEXT,TIME TEXT,PC_HEALTHXP TEXT,PC_GDP TEXT,USD_CAP TEXT,FLAG_CODES TEXT,TOTAL_SPEND TEXT);

select*from business_staging;

/*HISTORY TABLE*/
create table business_history(LOCATION varchar(50),TIME integer,PC_HEALTHXP numeric,PC_GDP numeric,USD_CAP numeric,FLAG_CODES varchar(10),TOTAL_SPEND numeric);

insert into business_history(LOCATION,TIME,PC_HEALTHXP,PC_GDP,USD_CAP,FLAG_CODES,TOTAL_SPEND)
select LOCATION,TIME::integer,PC_HEALTHXP::numeric,PC_GDP::numeric,USD_CAP::numeric,FLAG_CODES,TOTAL_SPEND::numeric from business_staging;

select*from business_history;

/*PROCEDURE*/
CREATE PROCEDURE business_proc()
LANGUAGE 'plpgsql'
AS $BODY$
DECLARE
BEGIN
	
insert into business_history(LOCATION,TIME,PC_HEALTHXP,PC_GDP,USD_CAP,FLAG_CODES,TOTAL_SPEND)
select LOCATION,TIME::integer,PC_HEALTHXP::numeric,PC_GDP::numeric,USD_CAP::numeric,FLAG_CODES,TOTAL_SPEND::numeric from business_staging;

END;
$BODY$;