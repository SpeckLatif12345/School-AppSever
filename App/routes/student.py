from flask import Blueprint, request, jsonify
from App.models.students import Student
from App.models.class_mode import Class
from App.models import db


students_bp = Blueprint('students', __name__)

@students_bp.route("/", methods=["POST"])
def add_student():
    data = request.json


    if not data or "students" not in data:
        return jsonify({"error": "No students provided"}), 400

    class_name = data["class"]
    student_list = data["students"]


    try:
        #  Check  or Create class
        school_class = Class.query.filter_by(name=class_name).first()

        if not school_class:
            school_class = Class(name=class_name)
            db.session.add(school_class)
            #  Get ID without committing
            db.session.flush()

        students = [{"first_name": s["first_name"], "last_name": s["last_name"], "class_id": school_class.id  } for s in
                    student_list]

        #  Bulk insert
        db.session.bulk_insert_mappings(
            Student,
            students

        )

        db.session.commit()
        print(class_name)
        print(students)

        return jsonify({"message": " students added successfully", "count": len(students)}), 201

    except Exception as e:
        print(e)
        db.session.rollback()
        return jsonify({"error": str(e)}), 500


@students_bp.route("/<class_name>", methods=["GET"])
def get_students(class_name):
    school_class = Class.query.filter_by(name=class_name).first()

    if not school_class:
        return jsonify({"message": "students not found"}), 404


    students = Student.query.filter_by(class_id=school_class.id).all()

    return jsonify([
        {"id": s.id, "first_name": s.first_name, "last_name": s.last_name}
        for s in students
    ]), 201









