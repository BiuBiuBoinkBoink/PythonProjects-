from email.message import EmailMessage
import ssl 
import smtplib

email_sender = "9087l562kw@gmail.com"
user_password = ###Insert pw here 

email_receiver = "tivede8056@asoflex.com"

subject = "Testing"
body = """

Testing python code 


"""


em = EmailMessage()
em["From"] = email_sender
em["To"] = email_receiver
em["subject"] = subject
em.set_content(body)


context = ssl.create_default_context()



with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as smtp:
    smtp.login(email_sender, user_password)
    smtp.sendmail(email_sender, email_receiver, em.as_string())






