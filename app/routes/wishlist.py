from flask import Blueprint, jsonify, request

from app.extension import db
from app.decorators.auth import login_required
from app.models.wishlist import Wishlist
from app.models.product import Product

wishlist_bp = Blueprint(
    "wishlist",
    __name__
)



# ADD TO WISHLIST

@wishlist_bp.route("/wishlist", methods=["POST"])
@login_required
def add_to_wishlist(current_user):

    data = request.get_json()

    product_id = data.get("product_id")

    if not product_id:
        return jsonify({
            "message": "Product ID is required"
        }), 400

    product = Product.query.get(product_id)

    if not product:
        return jsonify({
            "message": "Product not found"
        }), 404

    exists = Wishlist.query.filter_by(
        user_id=current_user.id,
        product_id=product_id
    ).first()

    if exists:
        return jsonify({
            "message": "Product already in wishlist"
        }), 400

    wishlist = Wishlist(
        user_id=current_user.id,
        product_id=product_id
    )

    db.session.add(wishlist)
    db.session.commit()

    return jsonify({
        "message": "Product added to wishlist"
    }), 201


# VIEW WISHLIST

@wishlist_bp.route("/wishlist", methods=["GET"])
@login_required
def get_wishlist(current_user):

    wishlist = Wishlist.query.filter_by(
        user_id=current_user.id
    ).all()

    result = []

    for item in wishlist:

        result.append({

            "wishlist_id": item.id,

            "product_id": item.product.id,

            "name": item.product.name,

            "price": item.product.price,

            "image": item.product.image,

            "stock": item.product.stock,

            "category": item.product.category.name

        })

    return jsonify(result), 200



# REMOVE ONE ITEM
@wishlist_bp.route("/wishlist/<string:id>", methods=["DELETE"])
@login_required
def remove_wishlist(current_user, id):

    item = Wishlist.query.filter_by(
        id=id,
        user_id=current_user.id
    ).first()

    if not item:
        return jsonify({
            "message": "Wishlist item not found"
        }), 404

    db.session.delete(item)
    db.session.commit()

    return jsonify({
        "message": "Product removed from wishlist"
    }), 200



# CLEAR WISHLIST

@wishlist_bp.route("/wishlist", methods=["DELETE"])
@login_required
def clear_wishlist(current_user):

    Wishlist.query.filter_by(
        user_id=current_user.id
    ).delete()

    db.session.commit()

    return jsonify({
        "message": "Wishlist cleared"
    }), 200