import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

smtp_server = "smtp-relay.brevo.com"
port = 587
login = "001@smtp-brevo.com"
password = "6GJ"

sender_email = "100@gmail.com"
subject = "Important Update with Link"

# Read email addresses from file
with open("emails.txt", "r") as f:
    receiver_emails = [line.strip() for line in f if line.strip()]

# Email body with HTML link
html_body = """
<html>
  <body>
    <p>Hello,</p>
    <p>Please check our <a href="https://example.com">website here</a> for the latest info.</p>
    <p>Best regards,</p>
  </body>
</html>
"""

with smtplib.SMTP(smtp_server, port) as server:
    server.starttls()
    server.login(login, password)

    for receiver_email in receiver_emails:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg.attach(MIMEText(html_body, "html"))
        
        server.sendmail(sender_email, receiver_email, msg.as_string())
        print(f"Email sent to {receiver_email}")

print("Mass emails sent successfully.")
