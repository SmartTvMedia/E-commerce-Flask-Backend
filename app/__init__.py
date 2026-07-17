from flask import Flask
from app.extension import db,migrate
from app.config import DevelopmentConfig
from flask_cors import CORS
from app.routes.user import auth_bp
from app.routes.product import product_bp
from app.routes.admin import admin_bp
from app.routes.category import category_bp
from app.models import *


def create_app():
    
    app=Flask(__name__)
    app.config.from_object(DevelopmentConfig)
    db.init_app(app)
    migrate.init_app(app,db)
    CORS(app)


    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(product_bp)
    app.register_blueprint(category_bp)

    return app
