import datetime

from . import db
from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column


class ReportCache(db.Model):
    __tablename__ = 'report_cache'
    id : Mapped[int] = mapped_column(db.Integer, primary_key=True)
    report_data : Mapped[dict] = mapped_column(db.JSON)
    created_at  = mapped_column(db.DateTime , default=datetime.datetime.utcnow)