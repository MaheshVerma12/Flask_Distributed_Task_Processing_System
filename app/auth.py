from flask import Blueprint, request, jsonify 
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash 
from .models import db, User 

auth_bp=Blueprint("auth", __name__) 

@auth_bp.route("/register", methods=["POST"]) 
def register():
    data=request.json 
    user=User(
    username=data.get("username"),
    password=generate_password_hash(data.get("password")),
    role=data.get("role", "user")
    )
    db.session.add(user)
    db.session.commit()
    return jsonify({"message":"User registered successfully."}), 201 

@auth_bp.route("/login", methods=["POST"])
def login():
    data=request.json 
    user=User.query.filter_by(username=data["username"]).first()
    if not user or not check_password_hash(user.password, data["password"]):
        return jsonify({"message":"Username or password is wrong."}), 401 
    access_token=create_access_token(identity=user.username, 
                                     additional_claims={"role": user.role})
    
    return jsonify({"access_token":access_token}), 200 




