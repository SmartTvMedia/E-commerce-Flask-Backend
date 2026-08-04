from flask import Flask
from app.extension import db,migrate,mail
from app.config import DevelopmentConfig
from flask_cors import CORS
from app.routes.user import auth_bp
from app.routes.product import product_bp
from app.routes.admin import admin_bp
from app.routes.category import category_bp
from app.routes.order import order_bp
from app.routes.cart import cart_bp
from app.routes.review import review_bp
from app.routes.wishlist import wishlist_bp
from app.routes.profile import profile_bp
from app.routes.payment import payment_bp
from app.routes.shipping import shipping_bp
from app.models import *


def create_app():
    
    app=Flask(__name__)
    app.config.from_object(DevelopmentConfig)
    db.init_app(app)
    migrate.init_app(app,db)
    mail.init_app(app)
    CORS(app)


    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(product_bp)
    app.register_blueprint(category_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(order_bp)
    app.register_blueprint(review_bp)
    app.register_blueprint(wishlist_bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(payment_bp)
    app.register_blueprint(shipping_bp)
    return app
