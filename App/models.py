

from App import db
from sqlalchemy import String, Text, Integer, DATETIME, Date, JSON, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column



class Teacher(db.Model):
    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    selected_class :Mapped[str] = mapped_column(String, nullable=False)
    sign_in : Mapped[bool] = mapped_column(Boolean, nullable=False)


class Student(db.Model):
    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    first_name: Mapped[str] = mapped_column(String, nullable=False)
    last_name: Mapped[str] = mapped_column(String, nullable=False)
    class_id : Mapped[int] = mapped_column(Integer,ForeignKey("class.id"))
    grades = db.relationship("Grades", backref="student" , lazy="select")



class Question(db.Model):
        id : Mapped[int] = mapped_column(Integer,primary_key=True)
        class_name :Mapped[str] = mapped_column(String(50), nullable=False)
        subject :Mapped[str] = mapped_column(String(225), nullable=False)
        filename :Mapped[str] = mapped_column(String(225), nullable=False)
        file_path :Mapped[str] = mapped_column(String(225), nullable=False)

class Grades(db.Model):
    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    student_id : Mapped[int] = mapped_column(Integer,ForeignKey("student.id"))
    subject :Mapped[str] = mapped_column(String(225), nullable=False)
    class_score : Mapped[int] = mapped_column(Integer)
    exam_score : Mapped[int] = mapped_column(Integer)
    total_score : Mapped[int] = mapped_column(Integer)

    __table_args__ = (
        db.UniqueConstraint("student_id", "subject", name="unique_student_subject"),
    )



class Class(db.Model):
    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    name :Mapped[str] = mapped_column(String(50), nullable=False)
    students = db.relationship("Student", backref="class" , lazy="select")

