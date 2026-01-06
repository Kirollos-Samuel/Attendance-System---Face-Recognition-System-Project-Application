"""
Configuration management for the Attendance System application.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent


class Config:
    """Base configuration class."""
    
    # Flask configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'asdf#FGSgvasgf$5$WGT_attendance_change_in_production')
    
    # Database configuration
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URI',
        f"sqlite:///{BASE_DIR / 'instance' / 'attendance.db'}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Application configuration
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    # Server configuration
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5002))
    
    # Static files configuration
    STATIC_FOLDER = BASE_DIR / 'static'
    PROFILE_PICS_FOLDER = STATIC_FOLDER / 'profile_pics'
    CAPTURED_IMAGES_FOLDER = STATIC_FOLDER / 'captured_images'
    
    # Face recognition configuration
    FACE_RECOGNITION_THRESHOLD = float(os.getenv('FACE_RECOGNITION_THRESHOLD', '0.6'))
    RECOGNITION_INTERVAL_MS = int(os.getenv('RECOGNITION_INTERVAL_MS', '2000'))


class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True
    FLASK_ENV = 'development'


class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False
    FLASK_ENV = 'production'
    # Override with production secret key
    SECRET_KEY = os.getenv('SECRET_KEY') or Config.SECRET_KEY


class TestingConfig(Config):
    """Testing configuration."""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

