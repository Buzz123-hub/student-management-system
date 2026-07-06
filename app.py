"""
Student Management System - Flask Web Application
Main Flask application with routes and web interface
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from config.database import DatabaseConnection
from controllers.student_controller import StudentController
from models.student import Student
from utils.validation import Validator
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

# Initialize database connection on startup
DatabaseConnection.connect()


@app.route('/')
def index():
    """Home page with dashboard"""
    try:
        students = StudentController.get_all_students()
        stats = StudentController.get_student_statistics()
        return render_template('index.html', students=students, stats=stats)
    except Exception as e:
        flash(f'Error loading dashboard: {str(e)}', 'error')
        return render_template('index.html', students=[], stats={})


@app.route('/add', methods=['GET', 'POST'])
def add_student():
    """Add new student page"""
    if request.method == 'GET':
        return render_template('add_student.html')
    
    try:
        # Validate inputs
        first_name = request.form.get('first_name', '').strip()
        last_name = request.form.get('last_name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()
        enrollment_date = request.form.get('enrollment_date', '').strip()
        gpa = request.form.get('gpa', '').strip()
        status = request.form.get('status', 'Active')
        address = request.form.get('address', '').strip()
        city = request.form.get('city', '').strip()
        state = request.form.get('state', '').strip()
        postal_code = request.form.get('postal_code', '').strip()
        
        # Validate required fields
        if not Validator.validate_name(first_name):
            return jsonify({'success': False, 'message': 'Invalid first name'})
        if not Validator.validate_name(last_name):
            return jsonify({'success': False, 'message': 'Invalid last name'})
        if not Validator.validate_email(email):
            return jsonify({'success': False, 'message': 'Invalid email'})
        if not Validator.validate_date(enrollment_date)[0]:
            return jsonify({'success': False, 'message': 'Invalid enrollment date'})
        
        # Validate optional fields
        if phone and not Validator.validate_phone(phone):
            return jsonify({'success': False, 'message': 'Invalid phone number'})
        if gpa:
            valid, gpa_value = Validator.validate_gpa(gpa)
            if not valid:
                return jsonify({'success': False, 'message': 'Invalid GPA (0.0-4.0)'})
            gpa = gpa_value
        else:
            gpa = None
        
        # Parse dates
        _, enrollment_date_obj = Validator.validate_date(enrollment_date)
        
        student = Student(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone if phone else None,
            enrollment_date=enrollment_date_obj,
            address=address if address else None,
            city=city if city else None,
            state=state if state else None,
            postal_code=postal_code if postal_code else None,
            gpa=gpa,
            status=status
        )
        
        success, message = StudentController.create_student(student)
        return jsonify({'success': success, 'message': message})
    
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})


@app.route('/student/<int:student_id>')
def view_student(student_id):
    """View student details"""
    try:
        student = StudentController.get_student_by_id(student_id)
        if not student:
            flash('Student not found', 'error')
            return redirect(url_for('index'))
        return render_template('student_detail.html', student=student)
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
        return redirect(url_for('index'))


@app.route('/edit/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):
    """Edit student details"""
    try:
        student = StudentController.get_student_by_id(student_id)
        if not student:
            if request.method == 'POST':
                return jsonify({'success': False, 'message': 'Student not found'})
            flash('Student not found', 'error')
            return redirect(url_for('index'))
        
        if request.method == 'GET':
            return render_template('edit_student.html', student=student)
        
        # Handle POST request
        first_name = request.form.get('first_name', '').strip()
        last_name = request.form.get('last_name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()
        gpa = request.form.get('gpa', '').strip()
        status = request.form.get('status', 'Active')
        address = request.form.get('address', '').strip()
        city = request.form.get('city', '').strip()
        state = request.form.get('state', '').strip()
        postal_code = request.form.get('postal_code', '').strip()
        
        # Validate
        if not Validator.validate_name(first_name):
            return jsonify({'success': False, 'message': 'Invalid first name'})
        if not Validator.validate_name(last_name):
            return jsonify({'success': False, 'message': 'Invalid last name'})
        if not Validator.validate_email(email):
            return jsonify({'success': False, 'message': 'Invalid email'})
        
        if gpa:
            valid, gpa_value = Validator.validate_gpa(gpa)
            if not valid:
                return jsonify({'success': False, 'message': 'Invalid GPA'})
            gpa = gpa_value
        else:
            gpa = student['gpa']
        
        updated_student = Student(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone if phone else None,
            enrollment_date=student['enrollment_date'],
            address=address if address else None,
            city=city if city else None,
            state=state if state else None,
            postal_code=postal_code if postal_code else None,
            gpa=gpa,
            status=status
        )
        
        success, message = StudentController.update_student(student_id, updated_student)
        return jsonify({'success': success, 'message': message})
    
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})


@app.route('/delete/<int:student_id>', methods=['POST'])
def delete_student(student_id):
    """Delete student"""
    try:
        success, message = StudentController.delete_student(student_id)
        return jsonify({'success': success, 'message': message})
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})


@app.route('/search')
def search():
    """Search students"""
    try:
        query = request.args.get('q', '').strip()
        filter_type = request.args.get('filter', 'all')
        
        if not query:
            students = []
        elif filter_type == 'status':
            students = StudentController.get_students_by_status(query)
        elif filter_type == 'city':
            students = StudentController.get_students_by_city(query)
        else:
            students = StudentController.search_students(query)
        
        return render_template('search.html', students=students, query=query, filter_type=filter_type)
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
        return render_template('search.html', students=[], query='')


@app.route('/reports')
def reports():
    """View reports and statistics"""
    try:
        stats = StudentController.get_student_statistics()
        return render_template('reports.html', stats=stats)
    except Exception as e:
        flash(f'Error loading reports: {str(e)}', 'error')
        return render_template('reports.html', stats={})


@app.route('/api/stats')
def api_stats():
    """API endpoint for statistics (JSON)"""
    try:
        stats = StudentController.get_student_statistics()
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return render_template('500.html'), 500


if __name__ == '__main__':
    # For development only
    app.run(debug=False, host='0.0.0.0', port=int(os.getenv('PORT', 5000)))
