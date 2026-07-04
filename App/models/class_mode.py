from . import db
from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column



class Class(db.Model):
    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    name : Mapped[str] = mapped_column(String(50), nullable=False)
    students = db.relationship("Student", backref="class" , lazy="select")