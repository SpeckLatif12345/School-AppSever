"""Here contains all the configuration variables"""

import os

"""
if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.abspath(os.path.dirname(__file__)) """


APP_DATA = os.path.join(os.getenv("APPDATA"), "SchoolAdmin")
os.makedirs(APP_DATA, exist_ok=True)

# upload folder path
UPLOAD_FOLDER = os.path.join(APP_DATA, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# database path
DATABASE_PATH = os.path.join(APP_DATA, "school.db")


# Database location
# DATABASE = os.path.join(BASE_DIR,"school.db")

# upload folder
# UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")


class Config:
    SECRET_KEY = "Chrispal_International_School"
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{DATABASE_PATH}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = UPLOAD_FOLDER
    ALLOWED_EXTENSIONS = {"pdf", "docx"}
