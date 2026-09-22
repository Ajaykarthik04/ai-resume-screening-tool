import os
import smtplib
from email.message import EmailMessage

def send_candidate_email(to_email, candidate_name, score, status):
    host = os.getenv("SMTP_HOST")
    port = int(os.getenv("SMTP_PORT", "587"))
    username = os.getenv("SMTP_USERNAME")
    password = os.getenv("SMTP_PASSWORD")
    sender = os.getenv("SMTP_FROM", username)

    if not all([host, username, password, sender, to_email]):
        return False, "SMTP is not configured"

    msg = EmailMessage()
    msg["Subject"] = f"Application Update - {status}"
    msg["From"] = sender
    msg["To"] = to_email
    msg.set_content(
        f"Dear {candidate_name},\n\n"
        f"Thank you for your application. Your resume was evaluated with a match score of {score:.1f}%.\n"
        f"Current status: {status}.\n\n"
        "Regards,\nRecruitment Team"
    )
    try:
        with smtplib.SMTP(host, port, timeout=20) as server:
            server.starttls()
            server.login(username, password)
            server.send_message(msg)
        return True, "Email sent"
    except Exception as e:
        return False, str(e)
