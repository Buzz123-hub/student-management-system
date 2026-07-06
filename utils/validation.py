"""
Validation Module
Handles input validation and sanitization
"""

import re
from datetime import datetime


class Validator:
    """
    Validates student data before processing
    """

    @staticmethod
    def validate_name(name):
        """
        Validate student name
        """
        if not name or len(name.strip()) == 0:
            print("✗ Name cannot be empty!")
            return False
        if len(name) > 50:
            print("✗ Name cannot exceed 50 characters!")
            return False
        if not re.match(r"^[a-zA-Z\s'-]+$", name):
            print("✗ Name can only contain letters, spaces, hyphens, and apostrophes!")
            return False
        return True

    @staticmethod
    def validate_email(email):
        """
        Validate email address
        """
        if not email or len(email.strip()) == 0:
            print("✗ Email cannot be empty!")
            return False
        if len(email) > 100:
            print("✗ Email cannot exceed 100 characters!")
            return False
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern, email):
            print("✗ Invalid email format!")
            return False
        return True

    @staticmethod
    def validate_phone(phone):
        """
        Validate phone number
        """
        if phone and len(phone.strip()) > 0:
            pattern = r'^[\d\s\-\+\(\)]{10,15}$'
            if not re.match(pattern, phone):
                print("✗ Invalid phone number format!")
                return False
        return True

    @staticmethod
    def validate_date(date_string):
        """
        Validate date format (YYYY-MM-DD)
        """
        if not date_string or len(date_string.strip()) == 0:
            print("✗ Date cannot be empty!")
            return False, None
        try:
            date_obj = datetime.strptime(date_string, '%Y-%m-%d').date()
            if date_obj > datetime.now().date():
                print("✗ Date cannot be in the future!")
                return False, None
            return True, date_obj
        except ValueError:
            print("✗ Invalid date format! Use YYYY-MM-DD")
            return False, None

    @staticmethod
    def validate_date_of_birth(date_string):
        """
        Validate date of birth
        """
        if not date_string or len(date_string.strip()) == 0:
            print("✗ Date of birth cannot be empty!")
            return False, None
        try:
            date_obj = datetime.strptime(date_string, '%Y-%m-%d').date()
            today = datetime.now().date()
            age = today.year - date_obj.year
            if age < 16:
                print("✗ Student must be at least 16 years old!")
                return False, None
            if age > 100:
                print("✗ Invalid date of birth!")
                return False, None
            return True, date_obj
        except ValueError:
            print("✗ Invalid date format! Use YYYY-MM-DD")
            return False, None

    @staticmethod
    def validate_gpa(gpa_string):
        """
        Validate GPA value
        """
        if not gpa_string or len(gpa_string.strip()) == 0:
            print("✗ GPA cannot be empty!")
            return False, None
        try:
            gpa = float(gpa_string)
            if gpa < 0.0 or gpa > 4.0:
                print("✗ GPA must be between 0.0 and 4.0!")
                return False, None
            return True, round(gpa, 2)
        except ValueError:
            print("✗ Invalid GPA format! Enter a number between 0.0 and 4.0")
            return False, None

    @staticmethod
    def validate_postal_code(postal_code):
        """
        Validate postal code
        """
        if postal_code and len(postal_code.strip()) > 0:
            if len(postal_code) > 10:
                print("✗ Postal code cannot exceed 10 characters!")
                return False
            if not re.match(r'^[a-zA-Z0-9\s\-]+$', postal_code):
                print("✗ Invalid postal code format!")
                return False
        return True

    @staticmethod
    def validate_status(status):
        """
        Validate student status
        """
        valid_statuses = ['Active', 'Inactive', 'Graduated']
        if status not in valid_statuses:
            print(f"✗ Invalid status! Valid options: {', '.join(valid_statuses)}")
            return False
        return True

    @staticmethod
    def validate_student_id(student_id):
        """
        Validate student ID
        """
        if not student_id or len(student_id.strip()) == 0:
            print("✗ Student ID cannot be empty!")
            return False, None
        try:
            id_int = int(student_id)
            if id_int <= 0:
                print("✗ Student ID must be a positive integer!")
                return False, None
            return True, id_int
        except ValueError:
            print("✗ Invalid Student ID! Enter a positive integer")
            return False, None
