# Setup Guide

This guide will help you set up the Attendance System on your local machine.

## Quick Start

### 1. Prerequisites

Ensure you have Python 3.8+ installed:

```bash
python --version
```

### 2. Clone and Setup

```bash
# Clone the repository
git clone https://github.com/Kirollos-Samuel/Attendance-System---Face-Recognition-System-Project-Application.git
cd Attendance-System---Face-Recognition-System-Project-Application

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration

Create a `.env` file in the root directory:

```env
SECRET_KEY=your-secret-key-here
DATABASE_URI=sqlite:///instance/attendance.db
FLASK_ENV=development
FLASK_DEBUG=True
PORT=5002
```

### 4. Add Profile Pictures

1. Place user profile images in `static/profile_pics/`
2. Name files as `FirstName_LastName.jpg` (or `.png`, `.jpeg`)
   - Example: `John_Doe.jpg`

### 5. Run the Application

```bash
python main.py
```

The application will be available at `http://localhost:5002`

## Troubleshooting

### Import Errors

If you encounter import errors, ensure you're running from the project root directory and the virtual environment is activated.

### Model Loading Issues

The first time you run the application, it may take a while to load the face recognition models. Be patient during the initial startup.

### Camera Access

- Ensure your browser has camera permissions
- Use HTTPS in production (required for camera access in some browsers)
- Check if another application is using the camera

### Database Issues

If you encounter database errors:
- Delete `instance/attendance.db` and restart
- Ensure the `instance/` directory is writable
- Check file permissions

## Production Deployment

For production deployment:

1. Set `FLASK_ENV=production` and `FLASK_DEBUG=False` in `.env`
2. Use a production WSGI server (e.g., Gunicorn)
3. Set up HTTPS
4. Use a production database (PostgreSQL recommended)
5. Configure proper security settings

## Need Help?

Open an issue on GitHub or check the main README.md for more information.

