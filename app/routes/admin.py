from flask import Blueprint, jsonify

from app.decorators.auth import admin_required

from app.models.user import User


admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/admin/dashboard",methods=["GET"])
@admin_required
def admin_dashboard(current_user):

    return jsonify({

        "message": "Welcome Admin",

        "admin": current_user.firstname,

        "role": current_user.role

    }), 200