from flask import request, jsonify, Blueprint
import jwt
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta

from app.extension import db
from app.models.user import User
from app.config import Config

from app.services.email_service import send_verification_email
from app.services.otp_service import save_otp, verify_otp

auth_bp = Blueprint("auth", __name__)


# ===========================
# REGISTER
# ===========================
@auth_bp.route("/register", methods=["POST"])
def add_user():

    data = request.get_json()

    if not data:
        return jsonify({
            "message": "Request body is required."
        }), 400

    firstname = data.get("firstname")
    lastname = data.get("lastname")
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    requirements = [
        "firstname",
        "lastname",
        "username",
        "email",
        "password"
    ]

    for item in requirements:

        if item not in data:

            return jsonify({
                "message": f"{item} is required"
            }), 400

    user_exist = User.query.filter_by(
        username=username
    ).first()

    if user_exist:

        return jsonify({
            "message": "Username already exists."
        }), 400

    email_exist = User.query.filter_by(
        email=email
    ).first()

    if email_exist:

        return jsonify({
            "message": "Email already exists."
        }), 400

    if len(password) < 8:

        return jsonify({
            "message": "Password must be at least 8 characters long."
        }), 400

    try:

        hashed_password = generate_password_hash(password)

        user = User(

            firstname=firstname,
            lastname=lastname,
            username=username,
            email=email,
            password=hashed_password

        )

        db.session.add(user)
        db.session.commit()

        # Generate OTP
        otp = save_otp(
            user.id,
            "verify_email"
        )

        # Send OTP
        send_verification_email(
            user.email,
            otp
        )

        return jsonify({

            "status": True,
            "message": "Registration successful. Verification code has been sent to your email.",
            "user_id": user.id

        }), 201

    except Exception as err:

        db.session.rollback()

        return jsonify({

            "error": str(err)

        }), 500


# ===========================
# VERIFY EMAIL
# ===========================
@auth_bp.route("/verify-email", methods=["POST"])
def verify_email():

    data = request.get_json()

    email = data.get("email")
    otp = data.get("otp")

    if not email or not otp:

        return jsonify({
            "message": "Email and OTP are required."
        }), 400

    user = User.query.filter_by(
        email=email
    ).first()

    if not user:

        return jsonify({
            "message": "User not found."
        }), 404

    status, message = verify_otp(

        user.id,
        otp,
        "verify_email"

    )

    if not status:

        return jsonify({
            "message": message
        }), 400

    user.is_verified = True

    db.session.commit()

    return jsonify({

        "status": True,
        "message": "Email verified successfully."

    }), 200
    
    
#RESEND OTP
    
@auth_bp.route("/resend-otp", methods=["POST"])
def resend_otp():

    data = request.get_json()

    email = data.get("email")

    if not email:
        return jsonify({
            "message": "Email is required."
        }), 400

    user = User.query.filter_by(email=email).first()

    if not user:
        return jsonify({
            "message": "User not found."
        }), 404

    if user.is_verified:
        return jsonify({
            "message": "Email is already verified."
        }), 400

    # Delete previous verification OTPs
    from app.models.otp import OTP

    OTP.query.filter_by(
        user_id=user.id,
        purpose="verify_email",
        is_used=False
    ).delete()

    db.session.commit()

    # Generate new OTP
    otp = save_otp(
        user.id,
        "verify_email"
    )

    # Send Email
    send_verification_email(
        user.email,
        otp
    )

    return jsonify({
        "status": True,
        "message": "A new verification code has been sent to your email."
    }), 200


# ===========================
# LOGIN
# ===========================
@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    email = data.get("email", "").strip()
    password = data.get("password", "").strip()

    user = User.query.filter_by(
        email=email
    ).first()

    if not user or not check_password_hash(
        user.password,
        password
    ):

        return jsonify({
            "error": "Invalid email or password."
        }), 401

    if not user.is_verified:

        return jsonify({
            "message": "Please verify your email first."
        }), 403

    token = jwt.encode(

        {
            "user_id": user.id,
            "exp": datetime.utcnow() + timedelta(hours=1)
        },

        Config.SECRET_KEY,

        algorithm="HS256"

    )

    return jsonify({

        "status": True,
        "message": "Login successful.",
        "token": token

    }), 200
    
    
# forgot password
    
@auth_bp.route("/forgot-password", methods=["POST"])
def forgot_password():

    data = request.get_json()

    email = data.get("email")

    if not email:

        return jsonify({
            "message": "Email is required."
        }), 400

    user = User.query.filter_by(
        email=email
    ).first()

    if not user:

        return jsonify({
            "message": "User not found."
        }), 404

    otp = save_otp(
        user.id,
        "forgot_password"
    )

    send_verification_email(
        user.email,
        otp
    )

    return jsonify({

        "status": True,
        "message": "Password reset OTP has been sent to your email."

    }), 200
    
    
# verify reset password OTP
    
@auth_bp.route("/verify-reset-otp", methods=["POST"])
def verify_reset_otp():

    data = request.get_json()

    email = data.get("email")
    otp = data.get("otp")

    if not email or not otp:

        return jsonify({
            "message": "Email and OTP are required."
        }), 400

    user = User.query.filter_by(
        email=email
    ).first()

    if not user:

        return jsonify({
            "message": "User not found."
        }), 404

    status, message = verify_otp(

        user.id,
        otp,
        "forgot_password"

    )

    if not status:

        return jsonify({
            "message": message
        }), 400

    return jsonify({

        "status": True,
        "message": "OTP verified successfully. You can now reset your password."

    }), 200
    
# reset password
    
@auth_bp.route("/reset-password", methods=["POST"])
def reset_password():

    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    if not email or not password:

        return jsonify({
            "message": "Email and new password are required."
        }), 400

    if len(password) < 8:

        return jsonify({
            "message": "Password must be at least 8 characters long."
        }), 400

    user = User.query.filter_by(
        email=email
    ).first()

    if not user:

        return jsonify({
            "message": "User not found."
        }), 404

    user.password = generate_password_hash(password)

    db.session.commit()

    return jsonify({

        "status": True,
        "message": "Password reset successful."

    }), 200