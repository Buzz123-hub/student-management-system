from flask import Flask, render_template, request, jsonify, redirect, url_for
from config.database import DatabaseConnection
from controllers.student_controller import StudentController
from models.student import Student
from utils.validation import Validator

app = Flask(__name__)

@app.route('/')
def index():
    students = StudentController.get_all_students()
    stats = StudentController.get_student_statistics()
    return render_template('index.html', students=students, stats=stats)

@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        try:
            student = Student(
                first_name=request.form['first_name'],
                last_name=request.form['last_name'],
                email=request.form['email'],
                phone=request.form.get('phone'),
                enrollment_date=request.form['enrollment_date'],
                address=request.form.get('address'),
                city=request.form.get('city'),
                state=request.form.get('state'),
                postal_code=request.form.get('postal_code'),
                gpa=float(request.form['gpa']) if request.form.get('gpa') else None,
                status=request.form.get('status', 'Active')
            )
            success, message = StudentController.create_student(student)
            return jsonify({'success': success, 'message': message})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)})
    return render_template('add_student.html')

@app.route('/student/<int:student_id>')
def view_student(student_id):
    student = StudentController.get_student_by_id(student_id)
    if not student:
        return redirect(url_for('index'))
    return render_template('student_detail.html', student=student)

@app.route('/edit/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):
    student = StudentController.get_student_by_id(student_id)
    if not student:
        return redirect(url_for('index'))
    if request.method == 'POST':
        updated = Student(
            first_name=request.form['first_name'],
            last_name=request.form['last_name'],
            email=request.form['email'],
            phone=request.form.get('phone'),
            enrollment_date=student['enrollment_date'],
            address=request.form.get('address'),
            city=request.form.get('city'),
            state=request.form.get('state'),
            postal_code=request.form.get('postal_code'),
            gpa=float(request.form['gpa']) if request.form.get('gpa') else None,
            status=request.form.get('status', 'Active')
        )
        success, message = StudentController.update_student(student_id, updated)
        return jsonify({'success': success, 'message': message})
    return render_template('edit_student.html', student=student)

@app.route('/delete/<int:student_id>', methods=['POST'])
def delete_student(student_id):
    success, message = StudentController.delete_student(student_id)
    return jsonify({'success': success, 'message': message})

@app.route('/search')
def search():
    query = request.args.get('q', '')
    if query:
        students = StudentController.search_students(query)
    else:
        students = []
    return render_template('search.html', students=students, query=query)

@app.route('/reports')
def reports():
    stats = StudentController.get_student_statistics()
    return render_template('reports.html', stats=stats)

if __name__ == '__main__':
    DatabaseConnection.connect()
    app.run(debug=True)
