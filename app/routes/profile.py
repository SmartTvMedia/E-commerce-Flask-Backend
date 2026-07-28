from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename
import os
import uuid
from werkzeug.security import generate_password_hash, check_password_hash
from app.extension import db
from app.decorators.auth import login_required
from app.models.user import User

profile_bp = Blueprint(
    "profile",
    __name__
)



# GET MY PROFILE

@profile_bp.route("/profile", methods=["GET"])
@login_required
def get_profile(current_user):

    return jsonify({

        "id": current_user.id,

        "firstname": current_user.firstname,

        "lastname": current_user.lastname,

        "username": current_user.username,

        "email": current_user.email,

        "phone_number": current_user.phone_number,

        "address": current_user.address,

        "city": current_user.city,

        "state": current_user.state,

        "country": current_user.country,

        "profile_image": current_user.profile_image,

        "role": current_user.role

    }), 200


@profile_bp.route("/profile", methods=["PUT"])
@login_required
def update_profile(current_user):

    phone_number = request.form.get("phone_number")
    address = request.form.get("address")
    city = request.form.get("city")
    state = request.form.get("state")
    country = request.form.get("country")

    image = request.files.get("profile_image")

    if phone_number is not None:
        current_user.phone_number = phone_number

    if address is not None:
        current_user.address = address

    if city is not None:
        current_user.city = city

    if state is not None:
        current_user.state = state

    if country is not None:
        current_user.country = country

  
    # Upload Profile Picture
  
    if image:

        filename = f"{uuid.uuid4()}_{secure_filename(image.filename)}"

        upload_folder = os.path.join(
            current_app.root_path,
            "static",
            "uploads"
        )

        os.makedirs(upload_folder, exist_ok=True)

        image.save(
            os.path.join(upload_folder, filename)
        )

        current_user.profile_image = filename

    db.session.commit()

    return jsonify({

        "message": "Profile updated successfully",

        "profile": {

            "firstname": current_user.firstname,

            "lastname": current_user.lastname,

            "username": current_user.username,

            "email": current_user.email,

            "phone_number": current_user.phone_number,

            "address": current_user.address,

            "city": current_user.city,

            "state": current_user.state,

            "country": current_user.country,

            "profile_image": current_user.profile_image

        }

    }), 200


# CHANGE PASSWORD
@profile_bp.route("/change-password", methods=["PATCH"])
@login_required
def change_password(current_user):

    data = request.get_json()

    current_password = data.get("current_password")
    new_password = data.get("new_password")

    if not current_password or not new_password:

        return jsonify({
            "message": "Current password and new password are required"
        }), 400

    if not check_password_hash(
        current_user.password,
        current_password
    ):

        return jsonify({
            "message": "Current password is incorrect"
        }), 400

    current_user.password = generate_password_hash(
        new_password
    )

    db.session.commit()

    return jsonify({

        "message": "Password changed successfully"

    }), 200