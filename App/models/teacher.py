from . import db
from sqlalchemy import String, Integer,  Boolean
from sqlalchemy.orm import Mapped, mapped_column





class Teacher(db.Model):
    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    selected_class :Mapped[str] = mapped_column(String, nullable=False)
    sign_in : Mapped[bool] = mapped_column(Boolean, nullable=False)