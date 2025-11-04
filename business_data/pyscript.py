import configparser
import psycopg2 
import logging
import os
from datetime import datetime
import email_script

try:
    l = logging.getLogger(__name__)
    log_name = datetime.now().strftime("C:\\Users\\zerub\\OneDrive\\Desktop\\Internship_Onemagnify\\business_data\\pyscript_%Y%m%d%H%M%S.log")
    l = logging.getLogger(log_name)
    logging.basicConfig(filename = log_name,format='%(asctime)s %(levelname)-8s %(message)s' ,level = 20, datefmt='%Y-%m-%d %H:%M:%S')
    l.log(20, "QUERY STARTED\n")

    config_file = "C:\\Users\\zerub\\OneDrive\\Desktop\\Internship_Onemagnify\\business_data\\data.config"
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

    main_dir = "C:\\Users\\zerub\\OneDrive\\Desktop\\Internship_Onemagnify\\business_data"
    db_s_tablename = 'business_staging'
    db_h_tablename = 'business_history'
    file_name = "samp_csv"

    with os.scandir(main_dir) as root_dir:
        for path in root_dir:
            if path.name.startswith(file_name) and path.is_file() and path.name.endswith("csv"):
                cursor.execute("truncate table " + db_s_tablename + ";")
                l.log(20, "staging table truncated successfully\n")
                conn.commit()

                l.log(20, "working with file" + path.path +"\n")
                sql = "COPY " + db_s_tablename + " FROM STDIN WITH (FORMAT csv, HEADER);"
                l.log(20, "working with script " + sql +"\n")
                cursor.copy_expert(sql,open(path.path, "r"))
                conn.commit()
                
                r_count = cursor.rowcount
                l.log(20, "Number of rows copied into "+ db_s_tablename +" is: " + str(r_count) + "\n")
                cursor.execute("call business_proc();")
                l.log(20, "SUCCESSFUL PROCEDURE CALL\n")
                l.log(20, "file "+path.name+" loaded into "+db_h_tablename+" from "+db_s_tablename +"\n")
                conn.commit()  
       
    email_script.send_email(sender, success_mail_recipient, password, file_name + " file loaded", str(r_count) + " Rows successfully loaded into " + db_h_tablename + " from "+file_name+" file")
    l.log(20, "email sent\n")
    l.log(20, "Query finished\n")

except Exception as e:
    error_msg = str(e)
    l.log(40, "Error occured" + "\n")
    with open(log_name,'r') as f:
        log_content = f.read()
    email_script.send_email(sender, error_mail_recipient, password, "Error", " Error occurred...Please check..." +"\n\n" + log_content + error_msg)

finally:
    cursor.close()
    conn.close()
