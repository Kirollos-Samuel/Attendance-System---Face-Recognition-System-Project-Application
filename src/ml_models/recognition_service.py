"""
Face recognition service using MTCNN for face detection and FaceNet for recognition.
"""
import os
import numpy as np
import cv2 as cv
from pathlib import Path
from typing import Optional, Tuple
import logging

try:
    from mtcnn import MTCNN
    from keras_facenet import FaceNet
except ImportError as e:
    logging.error(f"Required libraries not installed: {e}")
    raise

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global variables for loaded models
face_detector: Optional[MTCNN] = None
face_recognizer: Optional[FaceNet] = None
known_faces: dict = {}  # Dictionary to store known face embeddings: {name: embedding}


def load_recognition_models() -> None:
    """
    Load MTCNN face detector and FaceNet face recognizer models.
    This function should be called once at application startup.
    """
    global face_detector, face_recognizer
    
    if face_detector is None:
        try:
            logger.info("Loading MTCNN face detector...")
            face_detector = MTCNN()
            logger.info("MTCNN face detector loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load MTCNN: {e}")
            raise
    
    if face_recognizer is None:
        try:
            logger.info("Loading FaceNet model...")
            face_recognizer = FaceNet()
            logger.info("FaceNet model loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load FaceNet: {e}")
            raise
    
    # Load known faces from profile pictures directory
    load_known_faces()


def load_known_faces(profile_pics_dir: Optional[str] = None) -> None:
    """
    Load known faces from profile pictures directory.
    
    Args:
        profile_pics_dir: Path to directory containing profile pictures.
                         If None, uses default path from config.
    """
    global known_faces
    
    if face_detector is None or face_recognizer is None:
        logger.warning("Models not loaded. Call load_recognition_models() first.")
        return
    
    # Get profile pictures directory
    if profile_pics_dir is None:
        # Try to get from config, otherwise use default
        try:
            from src.config import Config
            profile_pics_dir = str(Config.PROFILE_PICS_FOLDER)
        except ImportError:
            # Fallback to relative path
            base_dir = Path(__file__).resolve().parent.parent.parent
            profile_pics_dir = str(base_dir / 'static' / 'profile_pics')
    
    profile_pics_path = Path(profile_pics_dir)
    
    if not profile_pics_path.exists():
        logger.warning(f"Profile pictures directory not found: {profile_pics_dir}")
        return
    
    known_faces.clear()
    supported_extensions = ['.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG']
    
    logger.info(f"Loading known faces from {profile_pics_dir}...")
    
    for image_file in profile_pics_path.iterdir():
        if image_file.suffix not in supported_extensions:
            continue
        
        try:
            # Extract name from filename (remove extension and replace underscores with spaces)
            name = image_file.stem.replace('_', ' ')
            
            # Read and process image
            img = cv.imread(str(image_file))
            if img is None:
                logger.warning(f"Could not read image: {image_file}")
                continue
            
            # Convert BGR to RGB (OpenCV uses BGR, MTCNN expects RGB)
            img_rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
            
            # Detect face
            detections = face_detector.detect_faces(img_rgb)
            
            if not detections:
                logger.warning(f"No face detected in {image_file}")
                continue
            
            # Get the largest face (most confident detection)
            largest_face = max(detections, key=lambda x: x['confidence'])
            
            # Extract face bounding box
            x, y, w, h = largest_face['box']
            # Ensure coordinates are within image bounds
            x = max(0, x)
            y = max(0, y)
            w = min(w, img_rgb.shape[1] - x)
            h = min(h, img_rgb.shape[0] - y)
            
            # Extract face region
            face_region = img_rgb[y:y+h, x:x+w]
            
            if face_region.size == 0:
                logger.warning(f"Invalid face region in {image_file}")
                continue
            
            # Get face embedding using FaceNet
            # FaceNet expects input shape (1, 160, 160, 3)
            # Resize face to 160x160
            face_resized = cv.resize(face_region, (160, 160))
            face_normalized = np.expand_dims(face_resized, axis=0)
            
            # Get embedding
            embedding = face_recognizer.embeddings(face_normalized)[0]
            
            # Store embedding
            known_faces[name] = embedding
            logger.info(f"Loaded face for: {name}")
            
        except Exception as e:
            logger.error(f"Error processing {image_file}: {e}")
            continue
    
    logger.info(f"Loaded {len(known_faces)} known faces")


def recognize_face_from_image(image: np.ndarray, threshold: float = 0.6) -> Optional[str]:
    """
    Recognize a face in the given image.
    
    Args:
        image: Input image as numpy array (BGR format from OpenCV)
        threshold: Similarity threshold for recognition (default: 0.6)
    
    Returns:
        Name of recognized person, "Unknown", "NO_FACE_DETECTED", or None on error
    """
    global face_detector, face_recognizer, known_faces
    
    if face_detector is None or face_recognizer is None:
        logger.error("Models not loaded. Call load_recognition_models() first.")
        return None
    
    if known_faces is None or len(known_faces) == 0:
        logger.warning("No known faces loaded. Load profile pictures first.")
        return "NO_FACE_DETECTED"
    
    try:
        # Convert BGR to RGB
        img_rgb = cv.cvtColor(image, cv.COLOR_BGR2RGB)
        
        # Detect faces
        detections = face_detector.detect_faces(img_rgb)
        
        if not detections:
            return "NO_FACE_DETECTED"
        
        # Get the largest/most confident face
        largest_face = max(detections, key=lambda x: x['confidence'])
        
        # Extract face bounding box
        x, y, w, h = largest_face['box']
        # Ensure coordinates are within image bounds
        x = max(0, x)
        y = max(0, y)
        w = min(w, img_rgb.shape[1] - x)
        h = min(h, img_rgb.shape[0] - y)
        
        # Extract face region
        face_region = img_rgb[y:y+h, x:x+w]
        
        if face_region.size == 0:
            return "NO_FACE_DETECTED"
        
        # Resize face to 160x160 for FaceNet
        face_resized = cv.resize(face_region, (160, 160))
        face_normalized = np.expand_dims(face_resized, axis=0)
        
        # Get embedding
        face_embedding = face_recognizer.embeddings(face_normalized)[0]
        
        # Compare with known faces using cosine similarity
        best_match = None
        best_similarity = float('inf')
        
        for name, known_embedding in known_faces.items():
            # Calculate cosine similarity (lower is better for distance, higher is better for similarity)
            # Using cosine distance: 1 - cosine_similarity
            cosine_similarity = np.dot(face_embedding, known_embedding) / (
                np.linalg.norm(face_embedding) * np.linalg.norm(known_embedding)
            )
            cosine_distance = 1 - cosine_similarity
            
            if cosine_distance < best_similarity:
                best_similarity = cosine_distance
                best_match = name
        
        # Check if similarity is above threshold
        # Note: threshold is for distance, so lower is better
        # We convert to similarity: similarity = 1 - distance
        similarity = 1 - best_similarity
        
        if similarity >= threshold:
            return best_match
        else:
            return "Unknown"
    
    except Exception as e:
        logger.error(f"Error during face recognition: {e}")
        return None

