from flask import Blueprint, request, jsonify
from App.models.grades import Grades
from App.models import db


grades_bp = Blueprint("grades", __name__)

@grades_bp.route("/", methods=["POST"])
def add_grade():
    data = request.json

    if not data:
        return jsonify({"error": "No grades provided"}), 400

    try:
        grades = []

        for g in data:

            student_id = g["student_id"]
            subject = g["subject"]


            class_percent = g["class_percent"]
            exam_percent = g["exam_percent"]


            #  Check if grade already exists
            existing = Grades.query.filter_by(
                student_id=student_id,
                subject=subject
            ).first()

            if existing:
                #  UPDATE
                existing.class_percent = class_percent
                existing.exam_percent = exam_percent


            else:
                grade = Grades(
                    student_id=student_id,
                    subject=subject,
                    class_percent=class_percent,
                    exam_percent=exam_percent,

                )

                grades.append(grade)

        db.session.add_all(grades)
        db.session.commit()
        for g in grades:
            print(g.student_id, g.subject, g.class_percent, g.exam_percent)


        return jsonify({
            "message": "Grades saved successfully",
            "count": len(grades)
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@grades_bp.route("/<class_name>", methods=["GET"])
def get_grades(class_name):
    grades = Grades.query.filter_by(class_name).all()
    return jsonify({"grades": grades})