from . import  db
from sqlalchemy import String, Integer,  ForeignKey
from sqlalchemy.orm import Mapped, mapped_column



class Student(db.Model):
    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    first_name: Mapped[str] = mapped_column(String, nullable=False)
    last_name: Mapped[str] = mapped_column(String, nullable=False)
    class_id : Mapped[int] = mapped_column(Integer,ForeignKey("class.id"))
    grades = db.relationship("Grades", backref="student" , lazy="select")