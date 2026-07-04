from flask import Blueprint, request, jsonify
from App.models.questions import Question
from App.models import db
from werkzeug.utils import secure_filename
import os
from App.config import Config


questions_bp = Blueprint("questions", __name__)

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in Config.ALLOWED_EXTENSIONS


@questions_bp.route("/", methods=["POST"])
def upload_question():


    # form-data
    files = request.files.getlist("files")
    class_name = request.form.get("class_name")
    subjects = request.form.getlist("subjects")

    if not files or len(files) == 0:
        return jsonify({"error": "No files uploaded"}), 400

    if len(files) != len(subjects):
        return jsonify({"error": "Files and subjects mismatch"}), 400

    if not class_name or not subjects:
        return jsonify({"error": "Missing class or subject"}), 400



    saved_questions = []

    for file,subject in zip(files, subjects):
        if file.filename == "":
            continue

        if file and allowed_file(file.filename):

            # create secure filenames
            filename = secure_filename(file.filename)
            safe_subject = secure_filename(subject)
            safe_class = secure_filename(class_name)

            #  uploads/JSS1/Math/
            folder_path = os.path.join(
                Config.UPLOAD_FOLDER,
                safe_class,
                safe_subject
            )

            os.makedirs(folder_path, exist_ok=True)


            file_path = os.path.join(folder_path, filename)

            file.save(file_path)

            question = Question(
                filename=filename,
                file_path=file_path,
                class_name=class_name,
                subject=subject
            )
            saved_questions.append(question)




    # bulk save
    if saved_questions:
        db.session.add_all(saved_questions)
        db.session.commit()

        return jsonify({
            "message": "Questions uploaded successfully",
            "count": len(saved_questions)
        }), 201



    return jsonify({"error": "Invalid file type"}), 400



@questions_bp.route("/<class_name>", methods=["POST"])
def view_questions(class_name):
    data = request.get_json()

    if not data or "selectedSubjects" not in data:
        return jsonify({"error": "No subjects selected"}), 400

    subjects = data["selectedSubjects"]
    print(subjects,class_name)

    questions = Question.query.filter(Question.class_name==class_name, Question.subject.in_(subjects)).all()
    print(questions)




    return jsonify([
        {
            "id": q.id,
            "filename": q.filename,
            "subject" : q.subject,
        }
        for q in questions
    ]),201





