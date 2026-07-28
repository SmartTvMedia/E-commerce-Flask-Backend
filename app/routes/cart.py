from flask import Blueprint, request, jsonify

from app.extension import db
from app.models.cart import Cart
from app.models.product import Product

from app.decorators.auth import login_required

cart_bp = Blueprint("cart", __name__)



# ADD TO CART

@cart_bp.route("/cart", methods=["POST"])
@login_required
def add_to_cart(current_user):

    data = request.get_json()

    product_id = data.get("product_id")
    quantity = data.get("quantity", 1)

    if not product_id:
        return jsonify({
            "message": "Product ID is required"
        }), 400

    if quantity <= 0:
        return jsonify({
            "message": "Quantity must be greater than zero"
        }), 400

    product = Product.query.get(product_id)

    if not product:
        return jsonify({
            "message": "Product not found"
        }), 404

    if product.stock == 0:
        return jsonify({
            "message": "This product is out of stock"
        }), 400

    cart_item = Cart.query.filter_by(
        user_id=current_user.id,
        product_id=product_id
    ).first()

    # Determine the final quantity the user wants
    if cart_item:
        desired_quantity = cart_item.quantity + quantity
    else:
        desired_quantity = quantity

    # One stock validation
    if desired_quantity > product.stock:
        return jsonify({
            "message": f"Only {product.stock} item(s) available in stock"
        }), 400

    # Save to cart
    if cart_item:
        cart_item.quantity = desired_quantity
    else:
        cart_item = Cart(
            user_id=current_user.id,
            product_id=product_id,
            quantity=desired_quantity
        )
        db.session.add(cart_item)

    db.session.commit()

    return jsonify({
        "message": "Product added to cart successfully",
        "product": product.name,
        "quantity": desired_quantity,
        "stock_remaining": product.stock - desired_quantity
    }), 201



# VIEW CART

@cart_bp.route("/cart", methods=["GET"])
@login_required
def get_cart(current_user):

    cart_items = Cart.query.filter_by(
        user_id=current_user.id
    ).all()

    result = []

    total = 0

    for item in cart_items:

        subtotal = item.product.price * item.quantity

        total += subtotal

        result.append({

            "cart_id": item.id,

            "product_id": item.product.id,

            "name": item.product.name,

            "price": item.product.price,

            "quantity": item.quantity,

            "subtotal": subtotal,

            "stock": item.product.stock,

            "image": item.product.image

        })

    return jsonify({

        "items": result,

        "cart_total": total

    }), 200



# UPDATE QUANTITY

@cart_bp.route("/cart/<string:id>", methods=["PUT"])
@login_required
def update_cart(current_user, id):

    cart_item = Cart.query.filter_by(
        id=id,
        user_id=current_user.id
    ).first()

    if not cart_item:
        return jsonify({
            "message": "Cart item not found"
        }), 404

    data = request.get_json()

    quantity = int(data.get("quantity", cart_item.quantity))

    if quantity <= 0:
        return jsonify({
            "message": "Quantity must be at least 1"
        }), 400

    if quantity > cart_item.product.stock:
        return jsonify({
            "message": f"Only {cart_item.product.stock} item(s) available in stock"
        }), 400

    cart_item.quantity = quantity

    db.session.commit()

    return jsonify({
        "message": "Cart updated"
    }), 200



# DELETE ONE ITEM

@cart_bp.route("/cart/<string:id>", methods=["DELETE"])
@login_required
def delete_cart_item(current_user, id):

    cart_item = Cart.query.filter_by(
        id=id,
        user_id=current_user.id
    ).first()

    if not cart_item:
        return jsonify({
            "message": "Cart item not found"
        }), 404

    db.session.delete(cart_item)

    db.session.commit()

    return jsonify({
        "message": "Item removed from cart"
    }), 200



# CLEAR CART

@cart_bp.route("/cart/remove", methods=["DELETE"])
@login_required
def clear_cart(current_user):

    Cart.query.filter_by(
        user_id=current_user.id
    ).delete()

    db.session.commit()

    return jsonify({
        "message": "Cart cleared"
    }), 200