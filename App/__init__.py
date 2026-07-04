from flask import Flask
from flask_cors import CORS
from App.models import db
from config import Config



app = Flask(__name__)
CORS(app)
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
