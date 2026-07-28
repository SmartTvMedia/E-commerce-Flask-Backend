from flask import Blueprint, request, jsonify, current_app
from app.extension import db
from app.models.product import Product
from app.models.category import Category
from app.decorators.auth import admin_required
from werkzeug.utils import secure_filename
import os
import uuid

product_bp = Blueprint("product", __name__)


@product_bp.route("/products", methods=["POST"])
@admin_required
def create_product(current_user):

    name = request.form.get("name")
    price = request.form.get("price")
    description = request.form.get("description")
    stock = request.form.get("stock")
    category_id = request.form.get("category_id")
    image = request.files.get("image")

 # Validation

    if not name:
        return jsonify({
            "message": "Product name is required"
        }), 400

    if not price:
        return jsonify({
            "message": "Price is required"
        }), 400

    if not stock:
        return jsonify({
            "message": "Stock is required"
        }), 400

    if not category_id:
        return jsonify({
            "message": "Category is required"
        }), 400

    category = Category.query.get(category_id)

    if not category:
        return jsonify({
            "message": "Category not found"
        }), 404

    filename = None

# Upload Image 

    if image:

        filename = f"{uuid.uuid4()}_{secure_filename(image.filename)}"

        upload_folder = os.path.join(
            current_app.root_path,
            "static",
            "uploads"
        )

        os.makedirs(upload_folder, exist_ok=True)

        image.save(
            os.path.join(upload_folder, filename)
        )

    # Save Product 

    product = Product(

        name=name.strip(),

        price=float(price),

        description=description,

        stock=int(stock),

        image=filename,

        category_id=category_id

    )

    db.session.add(product)
    db.session.commit()

    image_url = None

    if filename:
        image_url = request.host_url + "static/uploads/" + filename

    return jsonify({

        "message": "Product created successfully",

        "created_by": current_user.firstname,

        "product": {

            "id": product.id,

            "name": product.name,

            "price": product.price,

            "description": product.description,

            "stock": product.stock,

            "image": image_url,

            "category": category.name

        }

    }), 201


# ==========================================
# UPDATE PRODUCT
# ==========================================
@product_bp.route("/products/<string:id>", methods=["PUT"])
@admin_required
def update_product(current_user, id):

    product = Product.query.get(id)

    if not product:

        return jsonify({
            "message": "Product not found"
        }), 404

    name = request.form.get("name")
    price = request.form.get("price")
    description = request.form.get("description")
    stock = request.form.get("stock")
    category_id = request.form.get("category_id")

    if name:
        product.name = name.strip()

    if price:
        product.price = float(price)

    if description:
        product.description = description

    if stock:
        product.stock = int(stock)

    if category_id:

        category = Category.query.get(category_id)

        if not category:

            return jsonify({
                "message": "Category not found"
            }), 404

        product.category_id = category_id

    image = request.files.get("image")

    if image:

        filename = f"{uuid.uuid4()}_{secure_filename(image.filename)}"

        upload_folder = os.path.join(
            current_app.root_path,
            "static",
            "uploads"
        )

        os.makedirs(upload_folder, exist_ok=True)

        image.save(
            os.path.join(upload_folder, filename)
        )

        product.image = filename

    db.session.commit()

    image_url = None

    if product.image:
        image_url = request.host_url + "static/uploads/" + product.image

    return jsonify({

        "message": "Product updated successfully",

        "updated_by": current_user.firstname,

        "product": {

            "id": product.id,

            "name": product.name,

            "price": product.price,

            "description": product.description,

            "stock": product.stock,

            "image": image_url,

            "category": product.category.name

        }

    }), 200


# ==========================================
# DELETE PRODUCT
# ==========================================
@product_bp.route("/products/<string:id>", methods=["DELETE"])
@admin_required
def delete_product(current_user, id):

    product = Product.query.get(id)

    if not product:

        return jsonify({
            "message": "Product not found"
        }), 404

    # Delete image if it exists
    if product.image:

        image_path = os.path.join(
            current_app.root_path,
            "static",
            "uploads",
            product.image
        )

        if os.path.exists(image_path):
            os.remove(image_path)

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

        total_reviews = len(product.reviews)

        average_rating = 0

        if total_reviews > 0:

            average_rating = round(

                sum(review.rating for review in product.reviews)
                / total_reviews,

                1

            )

        result.append({

            "id": product.id,

            "name": product.name,

            "price": product.price,

            "description": product.description,

            "image": product.image,

            "stock": product.stock,

            "category": product.category.name,

            "average_rating": average_rating,

            "total_reviews": total_reviews

        })

    return jsonify(result), 200


@product_bp.route("/products/<string:id>", methods=["GET"])
def get_product(id):

    product = Product.query.get(id)

    if not product:

        return jsonify({

            "message": "Product not found"

        }), 404

    total_reviews = len(product.reviews)

    average_rating = 0

    if total_reviews > 0:

        average_rating = round(

            sum(review.rating for review in product.reviews)
            / total_reviews,

            1

        )

    reviews = []

    for review in product.reviews:

        reviews.append({

            "customer": review.user.firstname,

            "rating": review.rating,

            "comment": review.comment

        })

    return jsonify({

        "id": product.id,

        "name": product.name,

        "price": product.price,

        "description": product.description,

        "image": product.image,

        "stock": product.stock,

        "category": product.category.name,

        "average_rating": average_rating,

        "total_reviews": total_reviews,

        "reviews": reviews

    }), 200

@product_bp.route("/products/search", methods=["GET"])
def search_products():

    keyword = request.args.get("keyword")

    if not keyword:

        return jsonify({
            "message": "Keyword is required"
        }), 400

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

            "image": product.image,

            "category": product.category.name

        })

    return jsonify(result), 200