from email.message import EmailMessage
import smtplib

def send_email(sender,recipient,password,subject,message):

    email = EmailMessage()
    email["From"] = sender
    email["To"] = recipient
    email["Subject"] = subject
    email.set_content(message)

    smtp = smtplib.SMTP("smtp-mail.outlook.com", port=587)
    smtp.starttls()
    smtp.login(sender, password)
    smtp.sendmail(sender,recipient,email.as_string())
    smtp.quit()
    
    