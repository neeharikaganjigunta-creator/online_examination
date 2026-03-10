import smtplib
from email.message import EmailMessage
def sendmail(to,subject,body):
    server=smtplib.SMTP_SSL('smtp.gmail.com',465)
    server.login('neeharikaganjigunta@gmail.com','eqyp cjip hqta lcpa')
    msg=EmailMessage()
    msg['From']='neeharikaganjigunta@gmail.com'
    msg['To']=to
    msg['Subject']=subject
    msg.set_content(body)
    server.send_message(msg)
    server.close()