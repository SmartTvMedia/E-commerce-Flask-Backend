from flask import Blueprint, jsonify, request
from app.extension import db
from app.decorators.auth import login_required
from app.models.review import Review
from app.models.product import Product

review_bp = Blueprint(
    "review",
    __name__
)


@review_bp.route("/products/<string:product_id>/reviews", methods=["POST"])
@login_required
def add_review(current_user, product_id):

    product = Product.query.get(product_id)

    if not product:
        return jsonify({
            "message": "Product not found"
        }), 404

    existing_review = Review.query.filter_by(
        user_id=current_user.id,
        product_id=product_id
    ).first()

    if existing_review:
        return jsonify({
            "message": "You have already reviewed this product"
        }), 400

    data = request.get_json()

    rating = data.get("rating")
    comment = data.get("comment")

    if rating is None:
        return jsonify({
            "message": "Rating is required"
        }), 400

    if rating < 1 or rating > 5:
        return jsonify({
            "message": "Rating must be between 1 and 5"
        }), 400

    review = Review(
        user_id=current_user.id,
        product_id=product_id,
        rating=rating,
        comment=comment
    )

    db.session.add(review)
    db.session.commit()

    return jsonify({
        "message": "Review added successfully"
    }), 201



# GET PRODUCT REVIEWS

@review_bp.route("/products/<string:product_id>/reviews", methods=["GET"])
def get_reviews(product_id):

    reviews = Review.query.filter_by(
        product_id=product_id
    ).all()

    result = []

    for review in reviews:

        result.append({

            "review_id": review.id,

            "customer": review.user.firstname,

            "rating": review.rating,

            "comment": review.comment,

            "created_at": review.created_at

        })

    return jsonify(result), 200



# UPDATE REVIEW

@review_bp.route("/products/<string:product_id>/reviews", methods=["PUT"])
@login_required
def update_review(current_user, product_id):

    review = Review.query.filter_by(
        user_id=current_user.id,
        product_id=product_id
    ).first()

    if not review:

        return jsonify({
            "message": "Review not found"
        }), 404

    data = request.get_json()

    if "rating" in data:

        rating = data["rating"]

        if rating < 1 or rating > 5:

            return jsonify({
                "message": "Rating must be between 1 and 5"
            }), 400

        review.rating = rating

    if "comment" in data:

        review.comment = data["comment"]

    db.session.commit()

    return jsonify({

        "message": "Review updated successfully",

        "review": {

            "rating": review.rating,

            "comment": review.comment

        }

    }), 200



# DELETE REVIEW

@review_bp.route("/products/<string:product_id>/reviews", methods=["DELETE"])
@login_required
def delete_review(current_user, product_id):

    review = Review.query.filter_by(
        user_id=current_user.id,
        product_id=product_id
    ).first()

    if not review:

        return jsonify({
            "message": "Review not found"
        }), 404

    db.session.delete(review)

    db.session.commit()

    return jsonify({

        "message": "Review deleted successfully"

    }), 200