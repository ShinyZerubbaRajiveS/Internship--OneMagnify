import configparser
import psycopg2
import os
import logging
from datetime import datetime
import email_script

try:
    l = logging.getLogger(__name__)
    log_name = datetime.now().strftime("C:\\Users\\zerub\\OneDrive\\Desktop\\Internship_Onemagnify\\customer_data\\pyscript_%Y%m%d%H%M%S.log")
    l = logging.getLogger(log_name)
    logging.basicConfig(filename = log_name,format='%(asctime)s %(levelname)-8s %(message)s' ,level = 20, datefmt='%Y-%m-%d %H:%M:%S')
    l.log(20, "QUERY STARTED\n")

    config_file = "C:\\Users\\zerub\\OneDrive\\Desktop\\Internship_Onemagnify\\customer_data\\data.config"
    config = configparser.ConfigParser()
    config.read(config_file)

    config_default = config["DEFAULT"]
    db_user_name = config_default.get("db_user_name")
    db_user_pswd = config_default.get("db_user_pswd")
    db_name = config_default.get("db_name")
    db_host = config_default.get("db_host")
    db_port = config_default.get("db_port")

    config_email = config["EMAIL"]
    sender = config_email.get("email_sender")
    password = config_email.get("email_password")
    success_mail_recipient = config_email.get("success_mail_recipient")
    error_mail_recipient = config_email.get("error_mail_recipient")

    conn_string = "dbname=" + db_name + " user=" + db_user_name + " password=" + db_user_pswd + " host=" + db_host + " port=" + db_port
    conn = psycopg2.connect(conn_string)
    cursor = conn.cursor()
    l.log(20, "SUCCESSFUL CONNECTION\n")

    stage_table = 'customer_staging'
    hist_table = 'customer_history'
    invalid_table = 'invalid_table'
    temp_table1 = 'temp_customer_data1'
    temp_table2 = 'temp_customer_data2'
    file1_path = "C:\\Users\\zerub\\OneDrive\\Desktop\\Internship_Onemagnify\\customer_data\\customer_data1.csv"
    file2_path = "C:\\Users\\zerub\\OneDrive\\Desktop\\Internship_Onemagnify\\customer_data\\customer_data2.csv"

    if os.path.isfile(file1_path) and os.path.isfile(file2_path):
        cursor.execute("""CREATE TEMP TABLE temp_customer_data1 (
                CustomerID TEXT,
                Name TEXT,
                City TEXT,
                Ph_no TEXT  );""")    
        cursor.execute("""CREATE TEMP TABLE temp_customer_data2 (
                CustomerID TEXT,
                OrderID TEXT,
                OrderDate TEXT,
                Amount TEXT,
                Email TEXT);""")
        conn.commit()

        cursor.execute("TRUNCATE TABLE temp_customer_data1, temp_customer_data2;")
        conn.commit()

        sql1 = "COPY temp_customer_data1 FROM STDIN WITH (FORMAT csv, HEADER);"
        with open(file1_path, "r") as file:
            cursor.copy_expert(sql1, file)
        conn.commit()

        sql2 = "COPY temp_customer_data2 FROM STDIN WITH (FORMAT csv, HEADER);"
        with open(file2_path, "r") as file:
            cursor.copy_expert(sql2, file)
        conn.commit()

        cursor.execute("truncate table " + stage_table + ";")
        conn.commit()

        cursor.execute("call join_proc();")
        l.log(20, os.path.basename(file1_path) + " and " + os.path.basename(file2_path) + " are joined and loaded into " + stage_table + "\n")
        conn.commit()

        cursor.execute("SELECT COUNT(*) FROM customer_staging;")
        stage_row_count = cursor.fetchone()[0]
        l.log(20, str(stage_row_count)+" rows successfully loaded into customer_staging\n")
   
        cursor.execute("SELECT COUNT(*) FROM customer_staging WHERE len_check(Ph_no) = 'F'")
        fail_phone_count = cursor.fetchone()[0]
        l.log(20, "number of rows with invalid phone_no: "+str(fail_phone_count)+"\n")

        cursor.execute("SELECT COUNT(*) FROM customer_staging WHERE email_check(Email) = 'F';")
        invalid_email_count = cursor.fetchone()[0]
        l.log(20, "Number of rows with invalid email address: " + str(invalid_email_count) + "\n")

        cursor.execute("SELECT COUNT(*) FROM customer_history;")
        initial_row_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM invalid_table;")
        initial_invalid_row = cursor.fetchone()[0]

        cursor.execute("CALL customer_proc();")

        cursor.execute("SELECT COUNT(*) FROM customer_history;")
        final_row_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM invalid_table;")
        final_invalid_row = cursor.fetchone()[0]
        
        hist_row_count = final_row_count - initial_row_count
        l.log(20, str(hist_row_count)+" rows successfully loaded into customer_history\n")
        invalid_row_count = final_invalid_row - initial_invalid_row
        l.log(20, str(invalid_row_count) + " invalid data loaded into invalid_table\n")
        conn.commit()

 
    email_script.send_email(sender, success_mail_recipient, password, os.path.basename(file1_path)+" and "+os.path.basename(file2_path)+
                            " joined file loaded", str(hist_row_count) + " Rows successfully loaded into " + hist_table +" from "+
                              stage_table + " excluding "+ str(fail_phone_count)+" invalid phone numbers and "+ str(invalid_email_count)+
                              " invalid email address. "+" Also "+ str(invalid_row_count)+" invalid data are loaded into "+ invalid_table )
    l.log(20, "email sent\n")
    l.log(20, "Query finished\n")
    print("ALL DONE...")

except Exception as e:
    error_msg = str(e)
    l.log(40, "Error occured"+ "\n")
    with open(log_name,'r') as f:
        log_content = f.read()
    email_script.send_email(sender, error_mail_recipient, password, "Error", " Error occurred...Please check..." +"\n\n" + log_content + error_msg)

finally: 
    cursor.close()
    conn.close()
