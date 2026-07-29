from flask import Blueprint, jsonify
from app.decorators.auth import login_required
from app.extension import db
from app.models.cart import Cart
from app.models.payment import Payment
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.product import Product
from app.models.shipping import Shipping
from app.config import Config

import requests
import uuid
from datetime import datetime

payment_bp = Blueprint(
    "payment",
    __name__
)



# INITIALIZE PAYMENT

@payment_bp.route("/payments/initialize", methods=["POST"])
@login_required
def initialize_payment(current_user):

    cart_items = Cart.query.filter_by(
        user_id=current_user.id
    ).all()

    shipping = Shipping.query.filter_by(
        user_id=current_user.id
    ).first()

    if not shipping:
        return jsonify({
            "message": "Please add your shipping address before making payment."
        }), 400

    if not cart_items:
        return jsonify({
            "message": "Your cart is empty"
        }), 400

    total = 0

    for item in cart_items:

        if item.product.stock < item.quantity:

            return jsonify({
                "message": f"{item.product.name} only has {item.product.stock} item(s) left"
            }), 400

        total += item.product.price * item.quantity

    amount = int(total * 100)

    reference = str(uuid.uuid4())

    headers = {
        "Authorization": f"Bearer {Config.PAYSTACK_SECRET_KEY}",
        "Content-Type": "application/json"
    }
    
         
    payload = {
        
        "email": current_user.email,
        "amount": amount,
        "reference": reference
    }

    response = requests.post(
        "https://api.paystack.co/transaction/initialize",
        json=payload,
        headers=headers
    )

    data = response.json()

    if not data.get("status"):

        return jsonify({

            "message": "Unable to initialize payment",

            "error": data

        }), 400

    payment = Payment(

        user_id=current_user.id,

        amount=total,

        reference=reference,

        status="Pending"

    )

    db.session.add(payment)

    db.session.commit()

    return jsonify({

        "message": "Payment initialized",

        "authorization_url": data["data"]["authorization_url"],

        "access_code": data["data"]["access_code"],

        "reference": reference

    }), 200


# VERIFY PAYMENT

@payment_bp.route("/payments/verify/<string:reference>", methods=["GET"])
@login_required
def verify_payment(current_user, reference):

    payment = Payment.query.filter_by(
        reference=reference,
        user_id=current_user.id
    ).first()

    if not payment:
        return jsonify({
            "message": "Payment not found"
        }), 404

    if payment.status == "Success":
        return jsonify({
            "message": "Payment already verified",
            "reference": payment.reference
        }), 200

    headers = {
        "Authorization": f"Bearer {Config.PAYSTACK_SECRET_KEY}"
    }

    response = requests.get(
        f"https://api.paystack.co/transaction/verify/{reference}",
        headers=headers
    )

    result = response.json()

    if not result.get("status"):
        return jsonify({
            "message": "Verification failed",
            "error": result
        }), 400

    transaction = result["data"]

    if transaction["status"] != "success":
        return jsonify({
            "message": "Payment not successful"
        }), 400

    cart_items = Cart.query.filter_by(
        user_id=current_user.id
    ).all()

    shipping = Shipping.query.filter_by(
        user_id=current_user.id
    ).first()

    if not shipping:
        return jsonify({
            "message": "Shipping address not found."
        }), 400

    if not cart_items:
        return jsonify({
            "message": "Cart is empty"
        }), 400

    try:

        order = Order(

            user_id=current_user.id,

            shipping_first_name=shipping.first_name,

            shipping_last_name=shipping.last_name,

            shipping_phone=shipping.phone,

            shipping_country=shipping.country,

            shipping_state=shipping.state,

            shipping_city=shipping.city,

            shipping_address=shipping.address,

            shipping_postal_code=shipping.postal_code

        )

        db.session.add(order)

        db.session.flush()

        total = 0

        for item in cart_items:

            product = Product.query.get(item.product_id)

            if not product:
                raise Exception("Product not found")

            if product.stock < item.quantity:
                raise Exception(
                    f"{product.name} only has {product.stock} item(s) left"
                )

            product.stock -= item.quantity

            order_item = OrderItem(
                order_id=order.id,
                product_id=item.product_id,
                quantity=item.quantity,
                price=product.price
            )

            db.session.add(order_item)

            total += product.price * item.quantity

        order.total_price = total

        payment.status = "Success"

        payment.gateway_response = transaction.get(
            "gateway_response"
        )

        payment.paid_at = datetime.utcnow()

        Cart.query.filter_by(
            user_id=current_user.id
        ).delete()

        db.session.commit()

        return jsonify({

            "message": "Payment verified successfully",

            "order_id": order.id,

            "payment_reference": payment.reference,

            "amount_paid": payment.amount,

            "status": payment.status

        }), 200

    except Exception as err:

        db.session.rollback()

        return jsonify({

            "message": "Transaction failed",

            "error": str(err)

        }), 400