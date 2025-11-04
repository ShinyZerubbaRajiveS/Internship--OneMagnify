import psycopg2

conn = psycopg2.connect(host="localhost",dbname="demodb",user="postgres",password="zerubba",port=5432)

cursor=conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS myTable ( ID INTEGER, NAME VARCHAR(20), EMAIL CHAR(25), PHONE_NO INTEGER);""")

cursor.execute("""INSERT INTO person VALUES(1,'aaa',10,'male'),(2,'bbb',20,'female'),(3,'ccc',30,'male'),(4,'ddd',40,'female');""")

conn.commit()
cursor.close()
conn.close()
