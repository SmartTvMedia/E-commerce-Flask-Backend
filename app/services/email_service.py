from flask_mail import Message
from app.extension import mail
from flask import current_app


def send_verification_email(email, otp):

    subject = "Email Verification"

    body = f"""
Hello,

Your verification code is:

{otp}

This code will expire in 5 minutes.

Thank you for choosing 📦SmartStore 

please ignore this email, If you didn't initiate it 


📦SmartStore - Your One-Stop Online Shop !!!! happy shopping 
       
our wensite smartstore.com.ng
       
       smartstore Teams.
"""

    msg = Message(
        subject=subject,
        recipients=[email],
        body=body
    )

    mail.send(msg)