import configparser
import psycopg2
import logging
import os
from datetime import datetime

l = logging.getLogger(__name__)

config_file = "C:\\Users\\zerub\\OneDrive\\Desktop\\New folder\\candidate_data\\info.config"
config = configparser.ConfigParser()
config.read(config_file)
config_default = config["DEFAULT"]
db_user_name = config_default.get("db_user_name")
db_user_pswd = config_default.get("db_user_pswd")
db_name = config_default.get("db_name")
db_host = config_default.get("db_host")
db_port = config_default.get("db_port")

conn_string = "dbname=" + db_name + " user=" + db_user_name + " password=" + db_user_pswd + " host=" + db_host + " port=" + db_port
conn = psycopg2.connect(conn_string)
cursor = conn.cursor()

log_name = datetime.now().strftime("C:\\Users\\zerub\\OneDrive\\Desktop\\New folder\\candidate_data\\pyscript_%Y%m%d%H%M%S.log")
l = logging.getLogger(log_name)
logging.basicConfig(filename = log_name,format='%(asctime)s %(levelname)-8s %(message)s', level=20 , datefmt='%Y-%m-%d %H:%M:%S')
l.log(20, "QUERY STARTED")

main_dir = "C:\\Users\\zerub\\OneDrive\\Desktop\\New folder\\candidate_data"
db_tablename = 'candidate_staging'

with os.scandir(main_dir) as root_dir:
    for path in root_dir:
        if path.name.startswith("sample") and path.is_file() and path.name.endswith("csv"):
            cursor.execute("truncate table " + db_tablename + ";")
            conn.commit()
            l.log(20, "working with file" + path.path)
            sql = "COPY " + db_tablename + " FROM STDIN WITH (FORMAT csv, HEADER);"
            l.log(20, "working with script " + sql)
            cursor.copy_expert(sql,open(path.path, "r"))
            r_count = format(cursor.rowcount)

cursor.execute("call candidate_proc();")
conn.commit()
cursor.close()
conn.close()

l.log(20, "QUERY FINISH")