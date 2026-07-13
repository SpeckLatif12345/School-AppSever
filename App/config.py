"""Here contains all the configuration variables"""
import os
import sys

if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))


# Database location
DATABASE = os.path.join(BASE_DIR,"school.db")



# upload folder
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")


class Config:
    SECRET_KEY = "Chrispal_International_School"
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{DATABASE}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = UPLOAD_FOLDER
    ALLOWED_EXTENSIONS = {"pdf", "docx"}
