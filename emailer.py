import smtplib
from dotenv import load_dotenv
from email.message import EmailMessage
import os
import pathlib

load_dotenv()


PASSWORD = os.getenv('EMAIL_PASSWORD')
EMAIL_ADDRESS = os.getenv('EMAIL_ADDRESS')

SMTP_HOST = 'smtp.gmail.com'
SMTP_PORT = 465



def send_email(to, subject, body, attachment):
    message = EmailMessage()
    message['From'] = EMAIL_ADDRESS
    message['To'] = to
    message['Subject'] = subject
    message.set_content(body)
    message.add_attachment(attachment.read_bytes(), maintype = 'application', subtype =  'pdf'
                        ,filename = attachment.name)
    with smtplib.SMTP_SSL(SMTP_HOST,SMTP_PORT) as server:
        server.login(EMAIL_ADDRESS,PASSWORD)
        server.send_message(message)