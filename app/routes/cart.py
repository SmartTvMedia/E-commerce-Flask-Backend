from flask import Blueprint, jsonify, request,blueprint
from app.models.cart import Cart

cart = Blueprint('cart', __name__)
def get_cart():
    
    cart_items = Cart.query.all()
    cart_data = []
    
    for item in cart_items:
        cart_data.append({
            'id': item.id,
            'user_id': item.user_id,
            'total_price': item.total_price
        })
    
    return jsonify(cart_data)
