from flask import Flask
from .database import db
import os

def create_app():
    app = Flask(__name__)

    # Configuration
    app.config['SECRET_KEY'] = 'your-secret-key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///patients.db'
    app.config['UPLOAD_FOLDER'] = os.path.join('app', 'static', 'docs')

    # Initialize database
    db.init_app(app)

    # Register blueprint
    from app.routes import main
    app.register_blueprint(main)

    # Create database tables
    with app.app_context():
        db.create_all()

    return app
