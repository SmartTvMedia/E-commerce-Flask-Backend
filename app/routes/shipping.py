from flask import Blueprint, request, jsonify
from app.extension import db
from app.models.shipping import Shipping
from app.decorators.auth import login_required

shipping_bp = Blueprint(
    "shipping",
    __name__
)


@shipping_bp.route("/shipping", methods=["POST"])
@login_required
def create_shipping(current_user):

    data = request.get_json()

    first_name = data.get("first_name")
    last_name = data.get("last_name")
    phone = data.get("phone")
    country = data.get("country")
    state = data.get("state")
    city = data.get("city")
    address = data.get("address")
    postal_code = data.get("postal_code")

    required = [
        first_name,
        last_name,
        phone,
        country,
        state,
        city,
        address
    ]

    if not all(required):

        return jsonify({
            "message": "All required fields must be provided"
        }), 400

    shipping = Shipping.query.filter_by(
        user_id=current_user.id
    ).first()

    if shipping:

        return jsonify({
            "message": "Shipping address already exists. Please update it."
        }), 400

    shipping = Shipping(

        user_id=current_user.id,

        first_name=first_name,

        last_name=last_name,

        phone=phone,

        country=country,

        state=state,

        city=city,

        address=address,

        postal_code=postal_code

    )

    db.session.add(shipping)
    db.session.commit()

    return jsonify({

        "message": "Shipping address created successfully",

        "shipping_id": shipping.id

    }), 201


@shipping_bp.route("/shipping", methods=["GET"])
@login_required
def get_shipping(current_user):

    shipping = Shipping.query.filter_by(
        user_id=current_user.id
    ).first()

    if not shipping:

        return jsonify({
            "message": "Shipping address not found"
        }), 404

    return jsonify({

        "id": shipping.id,

        "first_name": shipping.first_name,

        "last_name": shipping.last_name,

        "phone": shipping.phone,

        "country": shipping.country,

        "state": shipping.state,

        "city": shipping.city,

        "address": shipping.address,

        "postal_code": shipping.postal_code

    }), 200



# UPDATE SHIPPING ADDRESS

@shipping_bp.route("/shipping", methods=["PUT"])
@login_required
def update_shipping(current_user):

    shipping = Shipping.query.filter_by(
        user_id=current_user.id
    ).first()

    if not shipping:

        return jsonify({
            "message": "Shipping address not found"
        }), 404

    data = request.get_json()

    shipping.first_name = data.get(
        "first_name",
        shipping.first_name
    )

    shipping.last_name = data.get(
        "last_name",
        shipping.last_name
    )

    shipping.phone = data.get(
        "phone",
        shipping.phone
    )

    shipping.country = data.get(
        "country",
        shipping.country
    )

    shipping.state = data.get(
        "state",
        shipping.state
    )

    shipping.city = data.get(
        "city",
        shipping.city
    )

    shipping.address = data.get(
        "address",
        shipping.address
    )

    shipping.postal_code = data.get(
        "postal_code",
        shipping.postal_code
    )

    db.session.commit()

    return jsonify({

        "message": "Shipping address updated successfully"

    }), 200