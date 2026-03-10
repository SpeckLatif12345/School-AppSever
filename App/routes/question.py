from flask import Blueprint, request, jsonify
from App.models import Question
from App import db
from werkzeug.utils import secure_filename
import os
from App.config import Config


questions_bp = Blueprint("questions", __name__)




def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in Config.ALLOWED_EXTENSIONS


@questions_bp.route("/", methods=["POST"])
def upload_question():

    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    class_name = request.json["student_class"]
    subject = request.json["subject"]

    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    if file and allowed_file(file.filename):

        filename = secure_filename(file.filename)

        # create subject folder path
        subject_folder = os.path.join(Config.UPLOAD_FOLDER, subject)

        # create folder if it does not exist
        os.makedirs(subject_folder, exist_ok=True)

        file_path = os.path.join(subject_folder, filename)

        file.save(file_path)

        question = Question(
            file_name=filename,
            file_path=file_path,
            class_name=class_name,
            suject=subject
        )

        db.session.add(question)
        db.session.commit()

        return jsonify({"message": "Question uploaded successfully"}), 201

    return jsonify({"error": "Invalid file type"}), 400



@questions_bp.route("/<class_name>", methods=["GET"])
def view_questions(class_name):

    questions = Question.query.filter_by(student_class=class_name).all()

    return jsonify([
        {
            "id": q.id,
            "file_name": q.file_name,
            "file_path": q.file_path,
            "subject" : q.subject,
        }
        for q in questions
    ])





