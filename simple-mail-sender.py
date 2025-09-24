import smtplib
from email.mime.text import MIMEText

smtp_server = "smtp-relay.brevo.com"
port = 587
login = "001@smtp-brevo.com"
password = "6GJ"

sender_email = "100@gmail.com"  # Replace with target email
receiver_email = "@hit.edu.in"  # Replace with target email

body = "This is the email body. Your custom command or message here."
msg = MIMEText(body)
msg["Subject"] = "Test Email"
msg["From"] = sender_email
msg["To"] = receiver_email

with smtplib.SMTP(smtp_server, port) as server:
    server.starttls()
    server.login(login, password)
    server.sendmail(sender_email, receiver_email, msg.as_string())
    print("Email sent successfully")