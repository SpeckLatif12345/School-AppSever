from flask import Blueprint, request, jsonify
from App.models import Grades
from App import db


grades_bp = Blueprint("grades", __name__)

@grades_bp.route("/", methods=["POST"])
def add_grade():
    data = request.json

    grade = Grades(class_name = data["class_name"], grades = data["grades"])
    db.session.add(grade)
    db.session.commit()

    return jsonify({"message": "Grades saved"})

@grades_bp.route("/<class_name>", methods=["GET"])
def get_grades(class_name):
    grades = Grades.query.filter_by(class_name).all()
    return jsonify({"grades": grades})