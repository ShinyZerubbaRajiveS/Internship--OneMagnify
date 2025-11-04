import configparser 

config = configparser.ConfigParser()

config.read("data.ini")

config_dev = config["Development"]

db_user_name = config_dev.get("db_user_name")
db_user_pswd = config_dev.get("db_user_pswd")
db_host = config_dev.get("db_host")
db_email = config_dev.get("db_email")
db_name = config_dev.get("db_name")

print("db_user_name=",db_user_name, "db_email=",db_email, "db_host=",db_host, "db_name=",db_name, "db_user_pswd=",db_user_pswd )

