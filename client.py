import smtplib
from email.mime.text import MIMEText

def send_email():
    sender = input("Enter your Gmail: ")
    password = input("Enter your App Password: ")
    receiver = input("Enter receiver email: ")
    subject = input("Enter subject: ")
    message_text = input("Enter message: ")

    # Create email
    message = MIMEText(message_text)
    message["Subject"] = subject
    message["From"] = sender
    message["To"] = receiver

    try:
        # Connect to SMTP server
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()

        # Login
        server.login(sender, password)

        # Send email
        server.sendmail(sender, receiver, message.as_string())

        print("✅ Email sent successfully!")

        server.quit()

    except Exception as e:
        print("❌ Error sending email:", e)

# Run program
send_email()