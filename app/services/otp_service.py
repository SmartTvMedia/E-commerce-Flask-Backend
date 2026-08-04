import random
from datetime import datetime, timedelta

from app.extension import db
from app.models.otp import OTP


def generate_otp():
    return str(random.randint(100000, 999999))


def save_otp(user_id, purpose):

    # Mark any previous unused OTPs for this purpose as used
    old_otps = OTP.query.filter_by(
        user_id=user_id,
        purpose=purpose,
        is_used=False
    ).all()

    for otp in old_otps:
        otp.is_used = True

    otp_code = generate_otp()

    otp = OTP(
        user_id=user_id,
        otp=otp_code,
        purpose=purpose,
        expires_at=datetime.utcnow() + timedelta(minutes=5)
    )

    db.session.add(otp)
    db.session.commit()

    return otp_code


def verify_otp(user_id, otp_code, purpose):

    otp = OTP.query.filter_by(
        user_id=user_id,
        otp=otp_code,
        purpose=purpose,
        is_used=False
    ).first()

    if not otp:
        return False, "Invalid OTP"

    if datetime.utcnow() > otp.expires_at:
        return False, "OTP has expired"

    otp.is_used = True
    db.session.commit()

    return True, "OTP verified successfully"