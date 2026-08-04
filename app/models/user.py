from app.extension import db
import uuid
from datetime import datetime


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(
        db.String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    firstname = db.Column(
        db.String(80),
        nullable=False
    )

    lastname = db.Column(
        db.String(80),
        nullable=False
    )

    username = db.Column(
        db.String(80),
        unique=True,
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )

    # NEW
    is_verified = db.Column(
        db.Boolean,
        default=False
    )

    role = db.Column(
        db.String(20),
        nullable=False,
        default="user"
    )

    phone_number = db.Column(
        db.String(20),
        nullable=True
    )

    address = db.Column(
        db.String(255),
        nullable=True
    )

    city = db.Column(
        db.String(100),
        nullable=True
    )

    state = db.Column(
        db.String(100),
        nullable=True
    )

    country = db.Column(
        db.String(100),
        nullable=True,
        default="Nigeria"
    )

    profile_image = db.Column(
        db.String(300),
        nullable=True
    )

    # NEW
    reset_token = db.Column(
        db.String(255),
        nullable=True
    )

    # NEW
    reset_token_expires = db.Column(
        db.DateTime,
        nullable=True
    )