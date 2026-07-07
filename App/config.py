"""Here contains all the configuration variables"""
import os

from App import BASE_DIR


# Database location
DATABASE = os.path.join(BASE_DIR, "..", "instance", "school.db")
print(DATABASE)

# Upload folder
STATIC_UPLOAD = os.path.join(BASE_DIR, "static", "uploads")

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

os.makedirs(STATIC_UPLOAD, exist_ok=True)

class Config:
    SECRET_KEY = "Chrispal_International_School"
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{DATABASE}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = UPLOAD_FOLDER
    STATIC_FOLDER = STATIC_UPLOAD
    ALLOWED_EXTENSIONS = {"pdf", "docx"}
