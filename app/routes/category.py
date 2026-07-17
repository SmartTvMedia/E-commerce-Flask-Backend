from flask import Blueprint, request, jsonify

from app.extension import db
from app.models.category import Category

from app.decorators.auth import admin_required


category_bp = Blueprint(
    "category",
    __name__
)
@category_bp.route(
    "/categories",
    methods=["POST"]
)
@admin_required
def create_category(current_user):

    data = request.get_json()

    if not data:

        return jsonify({
            "message":"No data provided"
        }),400


    name = data.get("name")
    description = data.get("description")


    if not name:

        return jsonify({
            "message":"Category name is required"
        }),400


    category_exist = Category.query.filter_by(
        name=name
    ).first()

    if category_exist:

        return jsonify({
            "message":"Category already exists"
        }),400


    category = Category(

        name=name,

        description=description

    )

    db.session.add(category)

    db.session.commit()


    return jsonify({

        "message":"Category created successfully",

        "category_id":category.id

    }),201
    
@category_bp.route(
    "/categories",
    methods=["GET"]
)
def get_categories():

    categories = Category.query.all()

    result=[]

    for category in categories:

        result.append({

            "id":category.id,

            "name":category.name,

            "description":category.description

        })

    return jsonify(result),200

@category_bp.route(
    "/categories/<string:id>",
    methods=["GET"]
)
def single_category(id):

    category = Category.query.get(id)

    if not category:

        return jsonify({

            "message":"Category not found"

        }),404


    return jsonify({

        "id":category.id,

        "name":category.name,

        "description":category.description

    }),200
    
@category_bp.route(
    "/categories/<string:id>",
    methods=["PUT"]
)
@admin_required
def update_category(current_user,id):

    category = Category.query.get(id)

    if not category:

        return jsonify({

            "message":"Category not found"

        }),404


    data=request.get_json()

    category.name=data.get(
        "name",
        category.name
    )

    category.description=data.get(
        "description",
        category.description
    )

    db.session.commit()

    return jsonify({

        "message":"Category updated"

    }),200
    
@category_bp.route(
    "/categories/<string:id>",
    methods=["DELETE"]
)
@admin_required
def delete_category(current_user,id):

    category=Category.query.get(id)

    if not category:

        return jsonify({

            "message":"Category not found"

        }),404


    db.session.delete(category)

    db.session.commit()

    return jsonify({

        "message":"Category deleted"

    }),200