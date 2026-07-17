from  app.extension import db


class Cart(db.Model):
    
    id = db.Column(db.String(36), primary_key=True)
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'))
    total_price = db.Column(db.Float)
    