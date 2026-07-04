from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, DateField, TextAreaField
from wtforms.validators import DataRequired, Optional, Email
from flask_wtf.file import FileField, FileAllowed

class SchoolConfigForm(FlaskForm):
    school_name : str = StringField('School Name',validators=[DataRequired()])
    motto : str  = StringField('Motto',validators=[DataRequired()])
    address : str = StringField('Address',validators=[DataRequired()])
    email : str = StringField('Email',validators=[DataRequired(),Email()])
    location : str = StringField('Location',validators=[DataRequired()])
    term : str = StringField('Term',validators=[DataRequired()])
    academic_year : int = StringField('Academic Year',validators=[DataRequired()])
    vacation_date = DateField("Vacation Date", format="%Y-%m-%d", validators=[Optional()])
    next_term_date = DateField("Next Term Date", format="%Y-%m-%d", validators=[Optional()])
    logo = FileField(
        "School Logo",
        validators=[FileAllowed(["jpg", "png", "jpeg"], "Images only!")]
    )

    submit = SubmitField("Save Settings")


class StudentBehaviourForm(FlaskForm):
    conduct : str = StringField('Conduct',validators=[DataRequired()])
    attitude : str = StringField('Attitude',validators=[DataRequired()])
    interest : str  = StringField('Interest',validators=[DataRequired()])
    class_teacher_remarks = TextAreaField(
        "Class Teacher Remarks",
        validators=[DataRequired()]
    )
    head_teacher_remarks = TextAreaField(
        "Head Teacher Remarks",
        validators=[DataRequired()]
    )
    submit = SubmitField("Save Settings")
