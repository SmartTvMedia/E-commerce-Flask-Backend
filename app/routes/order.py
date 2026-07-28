from flask import Blueprint, jsonify, request
from app.decorators.auth import login_required, admin_required
from app.extension import db
from app.models.cart import Cart
from app.models.order import Order
from app.models.order_item import OrderItem

order_bp = Blueprint(
    "order",
    __name__
)

@order_bp.route("/orders", methods=["GET"])
@login_required
def my_orders(current_user):

    orders = Order.query.filter_by(
        user_id=current_user.id
    ).order_by(
        Order.created_at.desc()
    ).all()

    result = []

    for order in orders:

        result.append({

            "order_id": order.id,

            "status": order.status,

            "total_price": order.total_price,

            "created_at": order.created_at

        })

    return jsonify(result), 200



# SINGLE ORDER

@order_bp.route("/orders/<string:id>", methods=["GET"])
@login_required
def order_details(current_user, id):

    order = Order.query.filter_by(
        id=id,
        user_id=current_user.id
    ).first()

    if not order:

        return jsonify({
            "message": "Order not found"
        }), 404

    items = []

    for item in order.items:

        items.append({

            "product": item.product.name,

            "image": item.product.image,

            "quantity": item.quantity,

            "price": item.price

        })

    return jsonify({

        "order_id": order.id,

        "status": order.status,

        "total_price": order.total_price,

        "created_at": order.created_at,

        "items": items

    }), 200



# ADMIN VIEW ALL ORDERS

@order_bp.route("/admin/orders", methods=["GET"])
@admin_required
def get_all_orders(current_user):

    orders = Order.query.order_by(
        Order.created_at.desc()
    ).all()

    result = []

    for order in orders:

        result.append({

            "order_id": order.id,

            "customer": order.user.firstname,

            "email": order.user.email,

            "status": order.status,

            "total_price": order.total_price,

            "created_at": order.created_at

        })

    return jsonify(result), 200


# ADMIN UPDATE ORDER STATUS

@order_bp.route("/admin/orders/<string:id>", methods=["PATCH"])
@admin_required
def update_order_status(current_user, id):

    order = Order.query.get(id)

    if not order:

        return jsonify({
            "message": "Order not found"
        }), 404

    data = request.get_json()

    status = data.get("status")

    allowed_status = [
        "Pending",
        "Processing",
        "Shipped",
        "Delivered",
        "Cancelled"
    ]

    if status not in allowed_status:

        return jsonify({
            "message": "Invalid status"
        }), 400

    order.status = status

    db.session.commit()

    return jsonify({

        "message": "Order updated successfully",

        "order_id": order.id,

        "customer": order.user.firstname,

        "new_status": order.status

    }), 200