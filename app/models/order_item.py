from app.extension import db
import uuid


class OrderItem(db.Model):
    __tablename__ = "order_items"

    id = db.Column(
        db.String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    order_id = db.Column(
        db.String(36),
        db.ForeignKey(
            "orders.id",
            name="fk_orderitems_order"
        ),
        nullable=False
    )

    product_id = db.Column(
        db.String(36),
        db.ForeignKey(
            "products.id",
            name="fk_orderitems_product"
        ),
        nullable=False
    )

    quantity = db.Column(
        db.Integer,
        default=1
    )

    price = db.Column(
        db.Float,
        nullable=False
    )

    product = db.relationship(
        "Product",
        backref="order_items"
    )