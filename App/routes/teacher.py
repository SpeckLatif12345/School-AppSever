from flask import Blueprint, request, jsonify
from App.models.teacher import Teacher
from App.models import db

teacher_bp = Blueprint('teacher', __name__)

  # sign up
@teacher_bp.route('/', methods=['POST'])
def teacher_setup():

    data = request.get_json(silent=True)
    class_name = data['class_name']
    sign_in = data['sign_in']
    teacher = Teacher.query.filter_by(selected_class=class_name).first()
    if teacher:
        if (teacher.sign_in):
            return jsonify({'message': 'login successfully '}), 200

        else:
            teacher.sign_in = True
            db.commit()
            return jsonify({'message': 'You have sign in successfully'}), 201


    teacher = Teacher(selected_class=class_name, sign_in=sign_in)
    db.session.add(teacher)
    db.session.commit()

    return jsonify({'message': 'You have sign in successfully'}),201





 # sign in
@teacher_bp.route('/<class_name>', methods=['GET'])
def signIn(class_name):
    if not class_name:
        return jsonify({'message': 'You have not sign in yet '}), 400

    teacher = Teacher.query.filter_by(selected_class=class_name).first()

    if not teacher:
         return jsonify({'message': 'You have not sign in yet '}),400

    if teacher.sign_in is False:
         return jsonify({'message': 'You have not sign in yet '}),400


    return jsonify({'message': 'You have sign in successfully' , 'signedIn' : teacher.sign_in }),201



# sign out
@teacher_bp.route('/<class_name>', methods=['POST'])
def signOut(class_name):
     teacher = Teacher.query.filter_by(selected_class=class_name).first()
     if  not teacher :
         return jsonify({'message': 'You have not sign in yet '}),400

     teacher.sign_in = False
     db.commit()
     return jsonify({'message': 'successfully signed out '}),201


  # delete teacher
@teacher_bp.route('/<class_name>', methods=['DELETE'])
def teacher_delete(class_name):
     teacher = Teacher.query.filter_by(selected_class=class_name).first()
     if not teacher:
         return jsonify({'message': 'You have not sign in yet '}),400

     db.session.delete(teacher)
     db.session.commit()
     return jsonify({'message': 'successfully deleted '}),201




