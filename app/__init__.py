from flask import Flask 
from flask_jwt_extended import JWTManager 
from .config import Config 
from .models import db 
from .routes import route_bp 
from .auth import auth_bp 
from flask_migrate import Migrate

def create_app():
    app=Flask(__name__)
    app.config.from_object(Config)           

    db.init_app(app)
    Migrate(app, db)
    JWTManager(app)

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(route_bp, url_prefix="/api") 

    return app 