from app.extension import db
import uuid


class Wishlist(db.Model):
    __tablename__ = "wishlist"

    id = db.Column(
        db.String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    user_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id"),
        nullable=False
    )

    product_id = db.Column(
        db.String(36),
        db.ForeignKey("products.id"),
        nullable=False
    )

    user = db.relationship(
        "User",
        backref="wishlist_items"
    )

    product = db.relationship(
        "Product",
        backref="wishlist_items"
    )