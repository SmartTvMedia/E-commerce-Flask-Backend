from app.extension import db
import uuid


class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(
        db.String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    price = db.Column(
        db.Float,
        nullable=False
    )

    description = db.Column(
        db.Text
    )

    image = db.Column(
        db.String(300)
    )

    stock = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )

    category_id = db.Column(
        db.String(36),
        db.ForeignKey(
            "categories.id",
            name="fk_products_category"
        ),
        nullable=False
    )