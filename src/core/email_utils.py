import smtplib
from email.message import EmailMessage
from src.core.config import settings
from src.core.logging import logger


async def send_verification_email(email: str, token: str):
    verify_link = f"{settings.BASE_URL}/auth/verify?token={token}"
    

    msg = EmailMessage()
    msg["Subject"] = "Verify your email"
    msg["From"] = settings.SMTP_FROM
    msg["To"] = email
    msg.set_content(
        f"""
Hello,

Please verify your email by clicking the link below:

{verify_link}

If you did not create this account, ignore this email.
"""
    )

    try:
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
            server.starttls()
            server.login(settings.SMTP_USER, settings.SMTP_PASS)
            server.send_message(msg)
    except Exception as e:
        logger.error(f"Email send failed: {e}")
        raise


async def send_password_reset_email(email: str, token: str):
    reset_link = f"{settings.BASE_URL}/reset-password?token={token}"

    msg = EmailMessage()
    msg["Subject"] = "Reset your password"
    msg["From"] = settings.SMTP_FROM
    msg["To"] = email
    msg.set_content(
        f"""
Hello,

Reset your password using the link below:

{reset_link}

If you did not request this, ignore this email.
"""
    )

    try:
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
            server.starttls()
            server.login(settings.SMTP_USER, settings.SMTP_PASS)
            server.send_message(msg)
    except Exception as e:
        logger.error(f"Password reset email failed: {e}")
        raise
