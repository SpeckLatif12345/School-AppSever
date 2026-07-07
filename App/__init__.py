
from flask import Flask
from flask_cors import CORS
from App.models import db
import os
import sys


def resource_path(relative_path):
    """Returns the correct path in development and after PyInstaller packaging."""
    if getattr(sys, "frozen", False):
        # Running from the packaged executable
        base_path = sys._MEIPASS
    else:
        # Running from source code
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# Folder where the executable (or app.py during development) lives
if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    print(BASE_DIR)



app = Flask(
    __name__,
    template_folder=resource_path("templates"),
    static_folder=resource_path("static")
)
CORS(app)





from config import Config
app.config.from_object(Config)
# passing app instance to db
db.init_app(app)


from App.models import *
from routes.grades import grades_bp
from routes.teacher import teacher_bp
from routes.question import questions_bp
from routes.student import students_bp
from routes.admin import admin_bp

app.register_blueprint(admin_bp , url_prefix="/admin")
app.register_blueprint(grades_bp ,url_prefix="/api/grades")
app.register_blueprint(teacher_bp , url_prefix="/api/teacher")
app.register_blueprint(students_bp , url_prefix="/api/students")
app.register_blueprint(questions_bp , url_prefix="/api/questions")
