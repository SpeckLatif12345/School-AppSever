from . import db
from sqlalchemy import String,  Integer
from sqlalchemy.orm import Mapped, mapped_column


class Question(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    class_name: Mapped[str] = mapped_column(String(50), nullable=False)
    subject: Mapped[str] = mapped_column(String(225), nullable=False)
    filename: Mapped[str] = mapped_column(String(225), nullable=False)
    file_path: Mapped[str] = mapped_column(String(225), nullable=False)