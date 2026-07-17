from flask import request,jsonify, Blueprint
import jwt
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
from app.extension import db
from app.models.user import User
from app.config import Config


auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def add_user():
    data = request.get_json()
    if not data:
        return jsonify ({'message':'request not found '}),400
    firstname = data.get('firstname')
    lastname = data.get('lastname')
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    
    requirements=['firstname','lastname','username','email','password']
    for item in requirements:
        if item not in data:
            return jsonify({'message':f'{item} is required'}),400
        
    
    user_exist = User.query.filter_by(username=username).first()
    if user_exist:
        return jsonify({'message':'user already exist'}),400
    
    email_exist = User.query.filter_by(email = email).first()
    if email_exist:
        return jsonify({'message':'email already exist'})
    
    if len(password) < 8:
        return jsonify({'message':'password must be at least 8 characters long in length'}),400
    try:
        harsh_password = generate_password_hash(password)
        
        user = User( 
            firstname = firstname,
            username = username,
            lastname = lastname,
            email = email,
            password = harsh_password
        )
        db.session.add(user)
        db.session.commit()
        return jsonify({'message':'user created successfully',
                        'user_id': user.id}),201
    
    except Exception as err:
        db.session.rollback()
        return jsonify({'error':str(err)}),500
    
    
@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email    = data.get('email', '').strip()
    password = data.get('password', '').strip()

    user = User.query.filter_by(email=email).first()

    if not user or not check_password_hash(user.password, password):
        return jsonify({"error": "Invalid email or password"}), 401
    
    # Login successful — generate the wristband (token)
    token = jwt.encode(
        {
            "user_id": user.id,
            "exp": datetime.utcnow() + timedelta(hours=1)
        },
       Config.SECRET_KEY,  # Use a secure secret key in production
        algorithm="HS256"
    )

    return jsonify({
        "status" : True,
        "message": "Login successful",
        "token"  : token
    }), 200
    
     