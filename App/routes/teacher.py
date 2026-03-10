from flask import Blueprint, request, jsonify
from App.models import Teacher
from App import db

teacher_bp = Blueprint('teacher', __name__)

"""  first sign in """
@teacher_bp.route('/', methods=['POST'])
def teacher_setup():

        data = request.get_json(silent=True)
        teacher = Teacher(selected_class=data["selected_class"], sign_in=data["sign_in"])
        db.session.add(teacher)
        db.session.commit()

        return jsonify({'message': 'You have sign in successfully'})


""" already signed in """
@teacher_bp.route('/<class_name>', methods=['GET'])
def teacher_signIn(class_name):
     teacher = Teacher.query.filter_by(selected_class=class_name).first()
     if not teacher:
         return jsonify({'message': 'You have not sign in yet '})

     return jsonify({'message': 'You have sign in successfully'})


