import smtplib
from email.message import EmailMessage


def send_email_report(sender_email, sender_password, recipient_email, attachment_path):
    msg = EmailMessage()
    msg["Subject"] = "Daily Hiring Intelligence Report"
    msg["From"] = sender_email
    msg["To"] = recipient_email

    msg.set_content("Attached is your automated hiring report.")

    with open(attachment_path, "rb") as f:
        file_data = f.read()
        file_name = attachment_path

    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="octet-stream",
        filename=file_name
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender_email, sender_password)
        smtp.send_message(msg)

    print("Email report sent successfully.")