import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'cardio-secure-key-2026'
    UPLOAD_FOLDER = os.path.join(os.getcwd(), 'uploads')
    MAX_CONTENT_LENGTH = 100 * 1024 * 1024  # 100 MB max upload
    ALLOWED_EXTENSIONS = {'avi', 'mp4', 'csv'}