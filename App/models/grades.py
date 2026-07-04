from sqlalchemy import String,  Integer,  ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from . import db



class Grades(db.Model):
    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    student_id : Mapped[int] = mapped_column(Integer,ForeignKey("student.id"))
    subject :Mapped[str] = mapped_column(String(225), nullable=False)
    class_percent : Mapped[int] = mapped_column(Integer)
    exam_percent : Mapped[int] = mapped_column(Integer)


    __table_args__ = (
        db.UniqueConstraint("student_id", "subject", name="unique_student_subject"),
    )


    @property
    def total(self):
        return (self.class_percent or 0 ) + (self.exam_percent or 0 )
