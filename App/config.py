"""Here contains all the configuration variables"""


class Config:
    SECRET_KEY = "Chrispal_International_School"
    SQLALCHEMY_DATABASE_URI = "sqlite:///school.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = "uploads"
    STATIC_FOLDER = "static/uploads"
    ALLOWED_EXTENSIONS = {"pdf", "docx"}
