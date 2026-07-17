from flask import Blueprint,request,jsonify
from app.extension import db
from app.models.product import Product
from app.decorators.auth import admin_required
from werkzeug.utils import secure_filename
from flask import current_app
import os


product_bp = Blueprint("product",__name__)


@product_bp.route("/products", methods=["POST"])
@admin_required
def create_product(current_user):

    name = request.form.get("name")
    price = request.form.get("price")
    description = request.form.get("description")

    image = request.files.get("image")

    filename = None

    if image:

        filename = secure_filename(image.filename)

        upload_folder = os.path.join(current_app.root_path, "static", "uploads")

        os.makedirs(upload_folder, exist_ok=True)

        image.save(os.path.join(upload_folder, filename))

    product = Product(
        name=name,
        price=price,
        description=description,
        image=filename
    )

    db.session.add(product)
    db.session.commit()

    return jsonify({
        "message": "Product created successfully",
        "created_by": current_user.firstname,
        "product": {
            "id": product.id,
            "name": product.name,
            "price": product.price,
            "description": product.description,
            "image": product.image
        }
    }), 201
    
@product_bp.route("/products/<string:id>", methods=["PUT"])
@admin_required
def update_product(current_user, id):

    product = Product.query.get(id)

    if not product:

        return jsonify({
            "message": "Product not found"
        }), 404

    product.name = request.form.get("name", product.name)

    product.price = request.form.get("price", product.price)

    product.description = request.form.get("description", product.description)

    image = request.files.get("image")

    if image:

        filename = secure_filename(image.filename)

        upload_folder = os.path.join(current_app.root_path, "static", "uploads")

        os.makedirs(upload_folder, exist_ok=True)

        image.save(os.path.join(upload_folder, filename))

        product.image = filename

    db.session.commit()

    return jsonify({

        "message": "Product updated successfully",

        "updated_by": current_user.firstname

    }), 200
    
    
@product_bp.route("/products/<string:id>", methods=["DELETE"])
@admin_required
def delete_product(current_user, id):

    product = Product.query.get(id)

    if not product:

        return jsonify({
            "message": "Product not found"
        }), 404

    db.session.delete(product)

    db.session.commit()

    return jsonify({

        "message": "Product deleted successfully",

        "deleted_by": current_user.firstname

    }), 200



@product_bp.route("/products", methods=["GET"])
def get_products():

    products = Product.query.all()

    result = []

    for product in products:
        result.append({
            "id": product.id,
            "name": product.name,
            "price": product.price,
            "description": product.description,
            "image" :product.image
        })

    return jsonify(result), 200



@product_bp.route("/products/<string:id>", methods=["GET"])
def get_product(id):

    product = Product.query.get(id)

    if not product:
        return jsonify({
            "message": "Product not found"
        }), 404

    return jsonify({
        "id": product.id,
        "name": product.name,
        "price": product.price,
        "description": product.description,
        "image": product.image
    }), 200
    
@product_bp.route("/products/search", methods=["GET"])
def search_products():

    keyword = request.args.get("keyword")

    products = Product.query.filter(
        Product.name.ilike(f"%{keyword}%")
    ).all()

    result = []

    for product in products:

        result.append({

            "id": product.id,

            "name": product.name,

            "price": product.price,

            "description": product.description,

            "image": product.image

        })

    return jsonify(result), 200
