create table myTable(s_no integer,name varchar(10),gender char(5),address varchar(10),ph_no integer);

select*from myTable

COPY myTable FROM 'C:\Users\zerub\OneDrive\Desktop\New folder\sample_csv _file.csv' DELIMITER','csv HEADER;