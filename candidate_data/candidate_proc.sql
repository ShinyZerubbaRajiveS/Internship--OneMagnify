/*procedure*/
CREATE PROCEDURE candidate_proc()
LANGUAGE 'plpgsql'
AS $BODY$
DECLARE
BEGIN
	
insert into candidate_history(s_no,name,gender,address,ph_no)
select s_no::integer,name,gender,address,ph_no::bigint from candidate_staging;

END;
$BODY$;

