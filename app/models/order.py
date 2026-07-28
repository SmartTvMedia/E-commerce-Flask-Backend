from app.extension import db
import uuid
from datetime import datetime


class Order(db.Model):
    __tablename__ = "orders"

    id = db.Column(
        db.String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    user_id = db.Column(
        db.String(36),
        db.ForeignKey("users.id", name="fk_orders_user"),
        nullable=False
    )

    total_price = db.Column(
        db.Float,
        default=0
    )

    status = db.Column( db.String(30), default="Pending")


    # SHIPPING SNAPSHOT

    shipping_first_name = db.Column( db.String(100), nullable=False)

    shipping_last_name = db.Column( db.String(100), nullable=False )

    shipping_phone = db.Column(db.String(20), nullable=False )

    shipping_country = db.Column( db.String(100), nullable=False )

    shipping_state = db.Column(  db.String(100), nullable=False)

    shipping_city = db.Column(db.String(100),nullable=False)

    shipping_address = db.Column( db.String(255), nullable=False )

    shipping_postal_code = db.Column( db.String(20), nullable=True)

    created_at = db.Column(db.DateTime,default=datetime.utcnow)

    # RELATIONSHIPS

    user = db.relationship( "User", backref="orders" )

    items = db.relationship( "OrderItem",backref="order", lazy=True, cascade="all, delete" )