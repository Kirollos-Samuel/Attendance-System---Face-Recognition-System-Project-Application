"""
Flask extensions module.
Initializes and exports Flask extensions used throughout the application.
"""
from flask_sqlalchemy import SQLAlchemy

# Initialize SQLAlchemy database instance
db = SQLAlchemy()

