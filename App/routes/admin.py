import json
import os
import tempfile

from flask import (
    Blueprint,
    request,
    url_for,
    render_template,
    redirect,
    flash,
    Response,
    send_from_directory,
)
from flask_weasyprint import HTML
from sqlalchemy.orm import joinedload
from werkzeug.utils import secure_filename

from App import app
from App.config import Config
from App.forms.settings import SchoolConfigForm, StudentBehaviourForm
from App.models import db
from App.models.class_mode import Class
from App.models.grades import Grades
from App.models.report_cache import ReportCache
from App.models.school_configuration import SchoolSettings, StudentBehaviour
from App.models.students import Student

# upload path
""" 
def data_path(relative_path):
    if getattr(sys, "frozen", False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    return os.path.join(base_path, relative_path) """

# app data path
APP_DATA = os.path.join(os.getenv("APPDATA"), "SchoolAdmin")
os.makedirs(APP_DATA, exist_ok=True)


# app data path
def app_data_path(*paths):
    return os.path.join(APP_DATA, *paths)


# create default settings if not existing
def get_settings_from_db():
    settings = SchoolSettings.query.first()

    # Create row if none exists
    if not settings:
        settings = SchoolSettings()
        db.session.add(settings)
        db.session.commit()

    return settings


# get behaviour settings from db
def get_behaviour_from_db():
    behaviour = StudentBehaviour.query.first()
    if not behaviour:
        behaviour = StudentBehaviour()
        db.session.add(behaviour)
        db.session.commit()

    return behaviour


def get_report_data_from_db():
    report_data = ReportCache.query.first()
    if not report_data:
        report_data = ReportCache()
        db.session.add(report_data)
        db.session.commit()

    return report_data


# save settings
def save_settings(settings):
    db.session.commit()


admin_bp = Blueprint("admin", __name__)


# http to serve resources
@admin_bp.route("/uploads/<path:filename>")
def uploaded_file(filename):
    upload_folder = app_data_path("uploads")
    return send_from_directory(upload_folder, filename)


@app.route("/")
def home():
    return redirect(url_for("admin.home"))


@admin_bp.route("/")
def home():
    return render_template("home.html")


@admin_bp.route("/classes")
def classes():
    classes = Class.query.all()

    class_data = [{"name": c.name, "student_count": len(c.students)} for c in classes]

    return render_template("classes.html", class_data=class_data)


@admin_bp.route("/students")
def students_home():
    classes = Class.query.all()

    return render_template("students.html", classes=classes)


@admin_bp.route("/students/<int:class_id>")
def class_students(class_id):
    class_ = Class.query.get_or_404(class_id)
    students = class_.students

    return render_template("class_students.html", class_=class_, students=students)


@admin_bp.route("grades")
def grades_home():
    classes = Class.query.all()
    subjects = [s.subject for s in db.session.query(Grades.subject).distinct()]
    return render_template("grades.html", classes=classes, subjects=subjects)


@admin_bp.route("/grades/view")
def grades_view():
    class_id = int(request.args.get("class_id"))
    subject = request.args.get("subject")
    students = (
        Student.query.options(joinedload(Student.grades))
        .filter_by(class_id=class_id)
        .all()
    )

    class_name = Class.query.get(class_id)

    grade_rows = []

    for s in students:

        # Find the first  matching  subject grade using next function
        grade = next((g for g in s.grades if g.subject == subject), None)

        class_percent = grade.class_percent if grade else 0
        exam_percent = grade.exam_percent if grade else 0

        total = class_percent + exam_percent

        # Determine letter grade
        if total >= 80:
            letter = "A"
            color = "green"

        elif total >= 70 < 80:
            letter = "B"
            color = "blue"

        elif total >= 60 < 69:
            letter = "C"
            color = "yellow"

        elif total >= 50 < 59:
            letter = "D"
            color = "orange"

        else:
            letter = "F"
            color = "red"

        grade_rows.append(
            {
                "student_id": s.id,
                "name": f"{s.first_name} {s.last_name}",
                "class_percent": class_percent,
                "exam_percent": exam_percent,
                "total": total,
                "letter": letter,
                "color": color,
            }
        )

    print(grade_rows)

    return render_template(
        "grades_view.html",
        grade_rows=grade_rows,
        class_name=class_name,
        subject=subject,
    )


@admin_bp.route("/settings")
def settings_home():
    return render_template("settings.html")


@admin_bp.route("/settings/school", methods=["GET", "POST"])
def school_settings():
    form = SchoolConfigForm()
    settings = get_settings_from_db()

    if request.method == "GET" and settings:
        form.school_name.data = settings.school_name
        form.motto.data = settings.motto
        form.address.data = settings.address
        form.email.data = settings.email
        form.location.data = settings.location
        form.term.data = settings.term
        form.academic_year.data = settings.academic_year
        form.vacation_date.data = settings.vacation_date
        form.next_term_date.data = settings.next_term_date

    if form.validate_on_submit():
        settings.school_name = form.school_name.data
        settings.motto = form.motto.data
        settings.address = form.address.data
        settings.email = form.email.data
        settings.location = form.location.data
        settings.term = form.term.data
        settings.academic_year = form.academic_year.data
        settings.vacation_date = form.vacation_date.data
        settings.next_term_date = form.next_term_date.data

        if form.logo.data:
            file = form.logo.data
            filename = secure_filename(file.filename)
            path = os.path.join(Config.STATIC_FOLDER, filename)
            file.save(path)
            # store logo path
            settings.logo_path = f"uploads/{filename}"

        save_settings(settings)  # saving settings

        return redirect(url_for("admin.settings_home"))

    return render_template("school_settings.html", form=form, settings=settings)


@admin_bp.route("/settings/behaviour", methods=["GET", "POST"])
def behaviour_settings():
    form = StudentBehaviourForm()
    behaviour = get_behaviour_from_db()

    if request.method == "GET" and behaviour:
        form.conduct.data = behaviour.conduct
        form.attitude.data = behaviour.attitude
        form.interest.data = behaviour.interest
        form.class_teacher_remarks.data = behaviour.class_teacher_remarks
        form.head_teacher_remarks.data = behaviour.head_teacher_remarks

    if form.validate_on_submit():
        behaviour.conduct = form.conduct.data
        behaviour.attitude = form.attitude.data
        behaviour.interest = form.interest.data
        behaviour.class_teacher_remarks = form.class_teacher_remarks.data
        behaviour.head_teacher_remarks = form.head_teacher_remarks.data

        save_settings(behaviour)

        return redirect(url_for("admin.settings_home"))

    return render_template("student_behaviour.html", form=form, behaviour=behaviour)


@admin_bp.route("/reports", methods=["GET"])
def reports_home():
    return render_template("reports.html")


@admin_bp.route("/reports/preview_report", methods=["GET", "POST"])
def preview_report():
    return render_template(
        "report_template.html",
        settings=get_settings_from_db(),
        behaviour=get_behaviour_from_db(),
    )


@admin_bp.route("/reports/print_report", methods=["GET", "POST"])
def print_reports():
    if request.method == "GET":
        return redirect(url_for("admin.select_class"))

    if request.method == "POST":
        student_ids = request.form.getlist("student_ids")

        # get list of students using id
        students = Student.query.filter(Student.id.in_(student_ids)).all()

        reports = []

        for student in students:
            grades = Grades.query.filter_by(student_id=student.id).all()

            reports.append(
                {
                    "student": student,
                    "grades": grades,
                }
            )

        return render_template(
            "reports/print.html",
            reports=reports,
            settings=get_settings_from_db(),
            behaviour=get_behaviour_from_db(),
        )


@admin_bp.route("/reports/select-class")
def select_class():
    classes = Class.query.order_by(Class.name).all()

    return render_template("reports/select_class.html", classes=classes)


@admin_bp.route("/reports/select-students/<int:class_id>")
def select_students(class_id):
    classroom = Class.query.get_or_404(class_id)

    students = (
        Student.query.filter_by(class_id=class_id).order_by(Student.last_name).all()
    )

    return render_template(
        "reports/select_students.html", classroom=classroom, students=students
    )


@admin_bp.route("/reports/upload_json_reports", methods=["POST"])
def upload_json_reports():
    file = request.files["json_file"]

    if not file:
        flash("Please select a JSON file.", "error")
        return redirect(url_for("admin.reports_home"))

    if not file.filename.endswith(".json"):
        flash("Only JSON files are allowed.", "error")
        return redirect(url_for("admin.reports_home"))

    data = json.load(file)
    students = data["students"]
    flash("JSON file Successfully Imported.", "success")

    return render_template(
        "reports/json/select_students.html",
        class_name=data["class"],
        students=students,
        json_data=data,
    )


@admin_bp.route("/reports/print_selected_json_reports", methods=["POST"])
def print_selected_json_reports():
    try:

        student_ids = request.form.getlist("student_ids")
        data = json.loads(request.form["json_data"])

    except Exception as e:
        flash(f"An error occured , please contact Admin : {e}", "error")
        print(e)
        return redirect(url_for("admin.reports_home"))

    class_name = data.get("class")
    students = data.get("students", [])
    totalAttendance = data.get("totalAttendance", 0)

    selected_students = [s for s in students if str(s["id"]) in student_ids]

    if not selected_students:
        flash("No students found .", "error")
        return redirect(url_for("admin.reports_home"))

    new_students = []

    for student in selected_students:
        new_student = {
            "id": student["id"],
            "name": student["name"],
            "subjects": {},
            "promoted_to": student.get("promoted_to", ""),
            "attendance": student.get("attendance", ""),
            "behaviour": student.get("behaviour", {}),
            "class_teacher_remarks": student.get("class_teacher_remarks", ""),
        }
        # .items() convert dictionary into  key and value , key:subject_name , value: {}
        for subject_name, subject in student["subjects"].items():
            classPercent = round(subject.get("classPercent", 0))
            examPercent = round(subject.get("examPercent", 0))

            total = round(classPercent + examPercent)
            # Determine letter grade
            if total >= 80:
                letter = "A"
                remarks = "Excellent"

            elif total >= 70 < 80:
                letter = "B"
                remarks = "Very Good"

            elif total >= 60 < 69:
                letter = "C"
                remarks = "Good"

            elif total >= 55 < 59:
                letter = "D"
                remarks = "Credit"

            elif total >= 50 < 54:
                letter = "E"
                remarks = "Pass"

            else:
                letter = "F"
                remarks = "Weak"

            new_student["subjects"][subject_name] = {
                "classPercent": classPercent,
                "examPercent": examPercent,
                "totalScore": total,
                "letter": letter,
                "remarks": remarks,
            }

        new_students.append(new_student)

    # creating report data for PDF
    report_data = {
        "class_name": class_name,
        "students": new_students,
        "totalAttendance": totalAttendance,
    }

    # save as JSON
    json_report = json.dumps(report_data)

    # save in database
    cache = ReportCache(report_data=json_report)

    db.session.add(cache)
    db.session.commit()

    return render_template(
        "reports/json/print_selected_json_reports.html",
        class_name=class_name,
        students=new_students,
        settings=get_settings_from_db(),
        behaviour=get_behaviour_from_db(),
        totalAttendance=totalAttendance,
        report_id=cache.id,
    )


@admin_bp.route("/reports/pdf/<int:report_id>", methods=["GET"])
def print_report_pdf(report_id):
    cache = ReportCache.query.get_or_404(report_id)
    data = json.loads(cache.report_data)
    class_name = data.get("class_name")

    html_string = render_template(
        "reports/json/print_selected_json_reports.html",
        class_name=class_name,
        students=data.get("students", ""),
        settings=get_settings_from_db(),
        behaviour=get_behaviour_from_db(),
        totalAttendance=data.get("totalAttendance", ""),
    )

    pdf = HTML(string=html_string, base_url=request.url_root).write_pdf()

    # deleting stored cache data
    db.session.delete(cache)
    db.session.commit()

    temp = tempfile.NamedTemporaryFile(suffix=".pdf", delete=False)

    temp.write(pdf)
    temp.close()

    os.startfile(temp.name)  # Windows

    return Response(status=204)
