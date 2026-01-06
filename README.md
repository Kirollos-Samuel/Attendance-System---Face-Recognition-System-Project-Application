# Attendance System - Face Recognition Application

A professional Flask-based web application for automated attendance tracking using face recognition technology. The system uses deep learning models to recognize faces in real-time and automatically log attendance records.

## Features

- **Real-time Face Recognition**: Uses MTCNN for face detection and FaceNet for face recognition
- **Automatic Attendance Logging**: Records attendance with timestamps and captured images
- **Web-based Interface**: Modern, responsive web interface with live camera feed
- **Database Storage**: SQLite database for storing attendance records
- **Profile Management**: Support for user profile pictures
- **RESTful API**: Clean API endpoints for attendance operations

## Technology Stack

- **Backend**: Flask 3.1.0
- **Database**: SQLite with SQLAlchemy ORM
- **Face Recognition**: TensorFlow, Keras, MTCNN, FaceNet
- **Frontend**: HTML5, JavaScript (ES6+), WebRTC
- **Computer Vision**: OpenCV, NumPy

## Prerequisites

- Python 3.8 or higher
- Webcam/Camera access
- 4GB+ RAM (8GB recommended for optimal performance)
- GPU support (optional, but recommended for faster processing)

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Kirollos-Samuel/Attendance-System---Face-Recognition-System-Project-Application.git
cd Attendance-System---Face-Recognition-System-Project-Application
```

### 2. Create Virtual Environment

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the root directory:

```env
SECRET_KEY=your-secret-key-here
DATABASE_URI=sqlite:///instance/attendance.db
FLASK_ENV=development
FLASK_DEBUG=True
PORT=5002
```

### 5. Initialize Database

The database will be automatically created on first run. To manually initialize:

```bash
python -c "from main import app, db; app.app_context().push(); db.create_all()"
```

## Usage

### Starting the Application

```bash
python main.py
```

The application will start on `http://localhost:5002` (or the port specified in your `.env` file).

### Adding User Profiles

1. Place user profile images in `static/profile_pics/` directory
2. Name the files as `FirstName_LastName.jpg` (or `.png`, `.jpeg`)
   - Example: `John_Doe.jpg`
3. The system will automatically recognize these users during attendance

### Accessing the Web Interface

1. Open your web browser
2. Navigate to `http://localhost:5002`
3. Allow camera access when prompted
4. The system will automatically recognize faces and log attendance

### API Endpoints

#### Recognize Face and Log Attendance

```http
POST /recognize
Content-Type: application/json

{
  "image": "data:image/jpeg;base64,..."
}
```

**Response:**
```json
{
  "name": "John_Doe",
  "time": "2025-01-06 12:30:45 UTC",
  "message": "Attendance recorded successfully",
  "user_image_url": "/static/profile_pics/John_Doe.jpg"
}
```

## Project Structure

```
Attendance-System---Face-Recognition-System-Project-Application/
│
├── src/
│   ├── __init__.py
│   ├── extensions.py          # Flask extensions (SQLAlchemy)
│   ├── config.py              # Configuration management
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── attendance.py      # Attendance database model
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   └── attendance_routes.py  # API routes
│   │
│   └── ml_models/
│       ├── __init__.py
│       └── recognition_service.py  # Face recognition service
│
├── static/
│   ├── index.html             # Web interface
│   ├── profile_pics/           # User profile pictures
│   └── captured_images/       # Captured attendance images
│
├── instance/
│   └── attendance.db          # SQLite database (auto-generated)
│
├── main.py                    # Application entry point
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (create this)
├── .gitignore                 # Git ignore rules
├── LICENSE                    # License file
└── README.md                  # This file
```

## Configuration

### Environment Variables

- `SECRET_KEY`: Flask secret key for session management
- `DATABASE_URI`: Database connection string
- `FLASK_ENV`: Environment (development/production)
- `FLASK_DEBUG`: Enable/disable debug mode
- `PORT`: Server port number

### Face Recognition Settings

The face recognition model uses:
- **Face Detection**: MTCNN (Multi-task CNN)
- **Face Recognition**: FaceNet embeddings with cosine similarity
- **Threshold**: 0.6 (configurable in `recognition_service.py`)

## Troubleshooting

### Camera Not Working
- Ensure camera permissions are granted in your browser
- Check if another application is using the camera
- Try a different browser

### Face Not Recognized
- Ensure good lighting conditions
- Face should be clearly visible and front-facing
- Check if profile picture exists in `static/profile_pics/`
- Verify profile picture filename matches the expected format

### Database Errors
- Ensure `instance/` directory exists and is writable
- Check database file permissions
- Try deleting `instance/attendance.db` and restarting

### Performance Issues
- Reduce recognition interval in `index.html` (RECOGNITION_INTERVAL_MS)
- Use GPU acceleration if available
- Reduce image resolution if needed

## Development

### Running in Development Mode

```bash
export FLASK_ENV=development
export FLASK_DEBUG=True
python main.py
```

### Code Style

This project follows PEP 8 style guidelines. Consider using:
- `black` for code formatting
- `flake8` for linting
- `mypy` for type checking

## Security Considerations

- Change the default `SECRET_KEY` in production
- Use environment variables for sensitive configuration
- Implement authentication for production deployments
- Regularly update dependencies for security patches
- Consider using HTTPS in production

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Author

**Kirollos Samuel**

- GitHub: [@Kirollos-Samuel](https://github.com/Kirollos-Samuel)

## Acknowledgments

- FaceNet model architecture
- MTCNN for face detection
- Flask community for excellent documentation
- OpenCV for computer vision capabilities

## Support

For issues, questions, or contributions, please open an issue on the GitHub repository.

---

**Note**: This application is for educational and demonstration purposes. For production use, consider additional security measures, authentication, and scalability improvements.

