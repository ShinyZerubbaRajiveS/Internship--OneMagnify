/*stage*/
create table customer_staging(CustomerID TEXT,Name TEXT,City TEXT,Ph_no TEXT,OrderID TEXT,OrderDate TEXT,Amount TEXT,Email TEXT);
select*from customer_staging;

/*hist*/
create table customer_history(CustomerID integer,Name varchar(30),City varchar(30),Ph_no bigint ,OrderID integer,OrderDate date,Amount numeric,Email varchar(20));
insert into customer_history(CustomerID,Name,City,Ph_no,OrderID,OrderDate,Amount,Email)
select CustomerID::integer,Name,City,Ph_no::bigint,OrderID::integer,OrderDate::date,Amount::numeric,Email from customer_staging;
select*from customer_history;

/*invalid*/
CREATE TABLE invalid_table(CustomerID TEXT,Name TEXT,City TEXT,Ph_no TEXT,OrderID TEXT,OrderDate TEXT,Amount TEXT,Email TEXT);
select*from invalid_table;

/*join jprocedure*/
CREATE PROCEDURE join_proc()
LANGUAGE 'plpgsql'
AS $BODY$
DECLARE
BEGIN

INSERT INTO customer_staging (CustomerID, Name, City,Ph_no, OrderID, OrderDate, Amount, Email) 
SELECT a.CustomerID, a.Name, a.City, a.Ph_no, b.OrderID, b.OrderDate, b.Amount, b.Email
FROM temp_customer_data1 a
JOIN temp_customer_data2 b ON a.CustomerID = b.CustomerID;

END;
$BODY$;

/*procedure*/
CREATE PROCEDURE customer_proc()
LANGUAGE plpgsql
AS $Body$
BEGIN
	
    INSERT INTO customer_history(CustomerID, Name, City, Ph_no, OrderID, OrderDate, Amount, Email)
    SELECT CustomerID::INTEGER, Name, City, Ph_no::BIGINT, OrderID::INTEGER, OrderDate::DATE, Amount::NUMERIC, Email
    FROM customer_staging
    WHERE len_check(Ph_no) = 'T' AND email_check(Email) = 'T';

    INSERT INTO invalid_table(CustomerID, Name, City, Ph_no, OrderID, OrderDate, Amount, Email)
    SELECT CustomerID, Name, City, Ph_no, OrderID, OrderDate, Amount, Email
    FROM customer_staging
    WHERE len_check(Ph_no) = 'F' OR email_check(Email) = 'F';
END;
$Body$;

/*function_1*/
CREATE FUNCTION len_check(a TEXT)
RETURNS TEXT AS $leng$
DECLARE
	
    len integer;
    result TEXT;

BEGIN
	
    SELECT length(a) into len;
    if len = 10 then
        result='T';
    else 
        result='F';
    end if;
    RETURN result;

END;
$leng$ LANGUAGE plpgsql;

/*function_2*/
CREATE OR REPLACE FUNCTION email_check(email TEXT)
RETURNS TEXT AS $$
DECLARE

    result TEXT;
BEGIN

    IF email LIKE '%@%' THEN
        result = 'T';
    ELSE
        result = 'F';
    END IF;
    RETURN result;

END;
$$ LANGUAGE plpgsql;


