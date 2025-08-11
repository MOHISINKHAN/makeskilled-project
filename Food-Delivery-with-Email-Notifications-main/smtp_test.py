import os
from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Load environment variables from .env
load_dotenv()

SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
SMTP_PORT = int(os.getenv('SMTP_PORT', 587))
SMTP_EMAIL = os.getenv('SMTP_EMAIL')
SMTP_PASSWORD = os.getenv('SMTP_PASSWORD')

def send_test_email():
    to_email = SMTP_EMAIL  # Send test to yourself
    subject = 'SMTP Test Email'
    content = '<h2>This is a test email from your Python SMTP setup.</h2>'
    msg = MIMEMultipart()
    msg['From'] = SMTP_EMAIL
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(content, 'html'))
    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_EMAIL, SMTP_PASSWORD)
            server.sendmail(SMTP_EMAIL, to_email, msg.as_string())
        print('Test email sent successfully!')
    except Exception as e:
        print(f'Error sending test email: {e}')

if __name__ == '__main__':
    print('SMTP_EMAIL:', SMTP_EMAIL)
    print('SMTP_PASSWORD:', SMTP_PASSWORD)
    send_test_email()
