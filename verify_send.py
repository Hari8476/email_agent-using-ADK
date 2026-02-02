import os
import sys
from dotenv import load_dotenv
from tools import send_email

# Redirect stdout/stderr to a file
sys.stdout = open('verify_log.txt', 'w')
sys.stderr = sys.stdout

load_dotenv()

recipient = "harikarrothu75@gmail.com"
subject = "Verification Test - Email Agent"
body = "This is a test email to verify the SMTP credentials for the Email Automation Agent. If you receive this, the automation is ready."

print(f"Testing sending to {recipient}...")
try:
    result = send_email(recipient, subject, body)
    print("Result:", result)
except Exception as e:
    print(f"EXCEPTION: {e}")

sys.stdout.close()
