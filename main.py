"""
Attendance System - Face Recognition Application
Main application entry point.
"""
import os
from pathlib import Path
from flask import Flask, send_from_directory

from src.config import Config
from src.extensions import db
from src.routes.attendance_routes import attendance_bp
from src.models.attendance import Attendance


def create_app(config_class=Config):
    """
    Application factory function.
    
    Args:
        config_class: Configuration class to use
    
    Returns:
        Flask application instance
    """
    app = Flask(
        __name__,
        static_folder=str(Path(__file__).parent / 'static'),
        instance_path=str(Path(__file__).parent / 'instance')
    )
    
    # Load configuration
    app.config.from_object(config_class)
    
    # Ensure instance folder exists
    instance_path = Path(app.instance_path)
    instance_path.mkdir(parents=True, exist_ok=True)
    
    # Initialize extensions
    db.init_app(app)
    
    # Register blueprints
    app.register_blueprint(attendance_bp, url_prefix='/')
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    # Serve static files and SPA routing
    @app.route('/', defaults={'path': ''})
    @app.route('/<path:path>')
    def serve(path):
        """Serve static files and handle SPA routing."""
        static_folder_path = Path(app.static_folder)
        
        if not static_folder_path.exists():
            return "Static folder not configured", 404
        
        # If path exists as a file, serve it
        if path and (static_folder_path / path).exists():
            return send_from_directory(str(static_folder_path), path)
        
        # Otherwise serve index.html (for SPA routing)
        index_path = static_folder_path / 'index.html'
        if index_path.exists():
            return send_from_directory(str(static_folder_path), 'index.html')
        
        return "index.html not found", 404
    
    return app


# Create application instance
app = create_app()


if __name__ == '__main__':
    # Run the application
    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG
    )
