import os

class Config:
    """Application configuration for TraceMedia."""
    
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    
    # Flask
    SECRET_KEY = os.environ.get("TRACEMEDIA_SECRET", "tracemedia-dev-secret-key-change-in-prod")
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max upload
    
    # Database
    DATABASE_PATH = os.path.join(BASE_DIR, "instance", "tracemedia.db")
    
    # Upload directories
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
    WATERMARKED_FOLDER = os.path.join(BASE_DIR, "static", "watermarked")
    VERIFY_FOLDER = os.path.join(BASE_DIR, "static", "verify")
    
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "bmp", "tiff"}
    
    # Watermark engine settings
    WATERMARK_STRENGTH = 50          # Alpha – embedding strength factor
    WATERMARK_BLOCK_SIZE = 8         # DCT block size (8×8)
    WATERMARK_PAYLOAD_BITS = 64      # Payload length in bits
    JPEG_QUALITY_FACTOR = 85         # Simulated social-media QF
    MASTER_SECRET_KEY = os.environ.get("TRACEMEDIA_WM_KEY", "tracemedia-master-wm-key-2026")
    
    # Rate limiting
    RATELIMIT_DEFAULT = "60/minute"
