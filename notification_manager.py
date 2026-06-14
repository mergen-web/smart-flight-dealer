import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

class NotificationManager:
    """Handles sending notifications via Twilio (SMS/WhatsApp)."""

    def __init__(self):
        self.client = Client(os.getenv("TWILIO_SID"), os.getenv("TWILIO_AUTH_TOKEN"))

    def send_sms(self, message_body):
        """Sends an SMS message."""
        self.client.messages.create(
            from_=os.getenv("TWILIO_VIRTUAL_NUMBER"),
            body=message_body,
            to=os.getenv("TWILIO_VERIFIED_NUMBER")
        )
        print("SMS alert sent successfully.")

    def send_whatsapp(self, message_body):
        """Sends a WhatsApp message."""
        self.client.messages.create(
            from_=f"whatsapp:{os.getenv('TWILIO_WHATSAPP_NUMBER')}", # Ensure this is in .env
            body=message_body,
            to=f"whatsapp:{os.getenv('TWILIO_VERIFIED_NUMBER')}"
        )
        print("WhatsApp alert sent successfully.")

    def send_emails(self, email_list, email_body):
        """Placeholder for email notification logic."""
        # You can implement smtplib here for a truly professional touch
        for email in email_list:
            print(f"Email notification triggered for {email}")
            # print(f"Body: {email_body}")
