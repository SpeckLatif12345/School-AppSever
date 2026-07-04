from . import db
from sqlalchemy import String, Integer , Date
from sqlalchemy.orm import Mapped, mapped_column
from datetime import date

class SchoolSettings(db.Model):
    id : Mapped[int] = mapped_column(Integer, primary_key=True)
    school_name : Mapped[str] = mapped_column(String(200), nullable=True  )
    motto : Mapped[str] = mapped_column(String(200),nullable=True)
    address : Mapped[str] = mapped_column(String(300),nullable=True)
    email : Mapped[str] = mapped_column(String(200),nullable=True)
    location : Mapped[str] = mapped_column(String(300),nullable=True   )
    logo_path : Mapped[str] = mapped_column(String(300),nullable=True)
    term : Mapped[str] = mapped_column(String(50),nullable=True)
    academic_year : Mapped[str] = mapped_column(String(50),nullable=True)
    vacation_date : Mapped[date] = mapped_column(Date ,nullable=True)
    next_term_date : Mapped[date] = mapped_column(Date,nullable=True)



class StudentBehaviour(db.Model):
    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    conduct : Mapped[str] = mapped_column(String(300),nullable=True)
    attitude : Mapped[str] = mapped_column(String(300) ,nullable=True)
    interest :  Mapped[str] = mapped_column(String(300),nullable=True)
    class_teacher_remarks :Mapped[str] = mapped_column(String(500), nullable=True)
    head_teacher_remarks :Mapped[str] = mapped_column(String(500),nullable=True)


