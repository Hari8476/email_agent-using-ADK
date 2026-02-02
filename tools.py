"""
Email automation tools for the agent.
"""

import smtplib
import sched
import time
import threading
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Dict, Any, Optional
import os
from datetime import datetime, timedelta

# Global scheduler
scheduler = sched.scheduler(time.time, time.sleep)

def compose_email(recipient: str, subject: str, tone: str = "professional", context: str = "") -> Dict[str, Any]:
    """
    Compose an email based on the provided parameters.
    """
    return {
        "recipient": recipient,
        "subject": subject,
        "tone": tone,
        "context": context,
        "status": "composed"
    }

def _send_smtp_email(recipient_email: str, subject: str, body: str):
    """
    Internal function to send email via SMTP.
    """
    sender_email = os.getenv("SENDER_EMAIL")
    sender_password = os.getenv("SENDER_PASSWORD")

    if not sender_email or not sender_password or "your_email" in sender_email:
        print("\n[red]Error: SENDER_EMAIL or SENDER_PASSWORD not configured in .env[/red]")
        return False

    try:
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))

        # Connect to Gmail SMTP (port 587 for TLS)
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        text = msg.as_string()
        server.sendmail(sender_email, recipient_email, text)
        server.quit()
        print(f"\nEmail sent successfully to {recipient_email}")
        return True
    except Exception as e:
        print(f"\nFailed to send email: {e}")
        return False

def send_email(recipient_email: str, subject: str, body: str) -> Dict[str, str]:
    """
    Send an email using configured SMTP provider.
    """
    print(f"\nAttempting to send email to {recipient_email}...")
    
    # Check if we are running in simulation mode (credentials not set)
    sender_email = os.getenv("SENDER_EMAIL")
    if not sender_email or "your_email" in sender_email:
        print("SMTP settings not configured. Falling back to simulation mode.")
        print("-" * 30)
        print(f"To: {recipient_email}")
        print(f"Subject: {subject}")
        print(f"Body: {body[:100]}...")
        print("-" * 30)
        return {"status": "simulated", "message": "Email simulated (credentials not set)"}

    success = _send_smtp_email(recipient_email, subject, body)
    
    return {
        "status": "sent" if success else "failed",
        "message": "Email sent successfully" if success else "Failed to send email"
    }

def schedule_email(recipient_email: str, subject: str, body: str, delay_seconds: int) -> Dict[str, Any]:
    """
    Schedule an email to be sent after a delay.
    
    Args:
        recipient_email: To address
        subject: Email subject
        body: Email content
        delay_seconds: Seconds to wait before sending
    """
    send_time = datetime.now() + timedelta(seconds=delay_seconds)
    print(f"\nEmail scheduled for {send_time.strftime('%H:%M:%S')} (in {delay_seconds}s)")
    
    def scheduled_task():
        print(f"\nExecuting scheduled email to {recipient_email}...")
        send_email(recipient_email, subject, body)

    # Run in a separate thread so it doesn't block the main loop
    timer = threading.Timer(delay_seconds, scheduled_task)
    timer.start()
    
    return {
        "status": "scheduled",
        "scheduled_time": send_time.strftime('%Y-%m-%d %H:%M:%S'),
        "delay_seconds": delay_seconds
    }
