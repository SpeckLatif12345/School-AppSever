from flask import Blueprint, request, jsonify
from App.models import Student
from App import db


students_bp = Blueprint('students', __name__)

@students_bp.route("/", methods=["POST"])
def add_student():
    data = request.json
    new_student = Student(
        name=data["name"],
        student_class=data["student_class"]
    )
    db.session.add(new_student)
    db.session.commit()
    return jsonify({"message": "Student added"}), 201




@students_bp.route("/<class_name>", methods=["GET"])
def get_students(class_name):
    students = Student.query.filter_by(class_name).all()
    return jsonify([
        {"id": s.id, "name": s.name}
        for s in students
    ])
