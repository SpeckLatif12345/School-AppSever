from App import db
from sqlalchemy import String, Text , Integer , DATETIME , Date , JSON
from sqlalchemy.orm import Mapped, mapped_column


class Teacher(db.Model):
    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    selected_class :Mapped[str] = mapped_column(String, nullable=False)
    sign_in : Mapped[str] = mapped_column(String, nullable=False)


class Student(db.Model):
    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    class_name :Mapped[str] = mapped_column(String, nullable=False)



class Question(db.Model):
        id : Mapped[int] = mapped_column(Integer,primary_key=True)
        class_name :Mapped[str] = mapped_column(String(50), nullable=False)
        subject :Mapped[str] = mapped_column(String(225), nullable=False)
        file_name :Mapped[str] = mapped_column(String(225), nullable=False)
        file_path :Mapped[str] = mapped_column(String(225), nullable=False)

class Grades(db.Model):
    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    class_name :Mapped[str] = mapped_column(String, nullable=False)
    Grades : Mapped[str] = mapped_column(JSON, nullable=False)

