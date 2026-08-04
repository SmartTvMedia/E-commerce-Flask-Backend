from app.extension import db
from datetime import datetime
import uuid


class OTP(db.Model):

    __tablename__ = "otps"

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

    otp = db.Column(
        db.String(6),
        nullable=False
    )

    purpose = db.Column(
        db.String(30),
        nullable=False
    )

    expires_at = db.Column(
        db.DateTime,
        nullable=False
    )

    is_used = db.Column(
        db.Boolean,
        default=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    user = db.relationship(
        "User",
        backref="otps"
    )