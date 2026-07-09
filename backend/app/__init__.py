from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import Config

db = SQLAlchemy()
migrate = Migrate()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app, origins=config_class.CORS_ORIGINS)
    
    # Register blueprints
    from app.routes import task_bp, jira_bp, health_bp
    app.register_blueprint(health_bp.bp)
    app.register_blueprint(task_bp.bp)
    app.register_blueprint(jira_bp.bp)
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    return app
