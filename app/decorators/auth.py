from functools import wraps

import jwt

from flask import request, jsonify, current_app

from app.models.user import User


def login_required(function):

    @wraps(function)

    def decorated(*args, **kwargs):

        auth_header = request.headers.get("Authorization")

        if not auth_header:

            return jsonify({
                "message": "Authorization token is missing"
            }), 401

        try:

            token = auth_header.split(" ")[1]

        except IndexError:

            return jsonify({
                "message": "Invalid Authorization Header"
            }), 401

        try:

            payload = jwt.decode(
                token,
                current_app.config["SECRET_KEY"],
                algorithms=["HS256"]
            )

            current_user = User.query.filter_by(
                id=payload["user_id"]
            ).first()

            if not current_user:

                return jsonify({
                    "message": "User not found"
                }), 404

        except jwt.ExpiredSignatureError:

            return jsonify({
                "message": "Token has expired"
            }), 401

        except jwt.InvalidTokenError:

            return jsonify({
                "message": "Invalid token"
            }), 401

        return function( current_user, *args,**kwargs )

    return decorated


# def admin_required(function):

#     @wraps(function)

#     @login_required

#     def decorated(current_user, *args, **kwargs):

#         if current_user.role != "admin":

#             return jsonify({
#                 "message": "Admin access only"
#             }), 403

#         return function(current_user,*args,**kwargs)
        


#     return decorated

def admin_required(function):

    @wraps(function)
    @login_required
    def decorated(current_user, *args, **kwargs):

        print("=" * 40)
        print("Logged in user:", current_user.email)
        print("User ID:", current_user.id)
        print("Role:", current_user.role)
        print("=" * 40)

        if current_user.role != "admin":
            return jsonify({
                "message": "Admin access only"
            }), 403

        return function(current_user, *args, **kwargs)

    return decorated