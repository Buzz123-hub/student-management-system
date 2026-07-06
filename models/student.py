"""
Student Model
Defines the Student data model and business logic
"""

from datetime import datetime


class Student:
    """
    Student model class representing a student record
    """

    def __init__(self, first_name, last_name, email, phone=None, date_of_birth=None,
                 enrollment_date=None, address=None, city=None, state=None,
                 postal_code=None, gpa=None, status='Active', student_id=None):
        """
        Initialize Student object
        """
        self.student_id = student_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone = phone
        self.date_of_birth = date_of_birth
        self.enrollment_date = enrollment_date
        self.address = address
        self.city = city
        self.state = state
        self.postal_code = postal_code
        self.gpa = gpa
        self.status = status

    def get_full_name(self):
        """
        Get student's full name
        Returns: Full name string
        """
        return f"{self.first_name} {self.last_name}"

    def get_age(self):
        """
        Calculate student's age
        Returns: Age in years
        """
        if self.date_of_birth:
            today = datetime.now().date()
            age = today.year - self.date_of_birth.year
            if (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day):
                age -= 1
            return age
        return None

    def get_enrollment_years(self):
        """
        Calculate years enrolled
        Returns: Number of years enrolled
        """
        if self.enrollment_date:
            today = datetime.now().date()
            years = today.year - self.enrollment_date.year
            if (today.month, today.day) < (self.enrollment_date.month, self.enrollment_date.day):
                years -= 1
            return years
        return 0

    def to_dict(self):
        """
        Convert student object to dictionary
        Returns: Dictionary representation
        """
        return {
            'student_id': self.student_id,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'email': self.email,
            'phone': self.phone,
            'date_of_birth': self.date_of_birth,
            'enrollment_date': self.enrollment_date,
            'address': self.address,
            'city': self.city,
            'state': self.state,
            'postal_code': self.postal_code,
            'gpa': self.gpa,
            'status': self.status
        }

    def __str__(self):
        """
        String representation of student
        """
        return f"Student(ID: {self.student_id}, Name: {self.get_full_name()}, Email: {self.email}, Status: {self.status})"

    def __repr__(self):
        """
        Official string representation
        """
        return self.__str__()


class StudentValidator:
    """
    Validates student data
    """

    @staticmethod
    def validate_for_creation(student):
        """
        Validate student data for creation
        Args:
            student (Student): Student object
        Returns: Tuple (Boolean, error message)
        """
        if not student.first_name or len(student.first_name.strip()) == 0:
            return False, "First name cannot be empty"
        if not student.last_name or len(student.last_name.strip()) == 0:
            return False, "Last name cannot be empty"
        if not student.email or len(student.email.strip()) == 0:
            return False, "Email cannot be empty"
        if not student.enrollment_date:
            return False, "Enrollment date cannot be empty"
        return True, "Valid"

    @staticmethod
    def validate_for_update(student):
        """
        Validate student data for update
        Args:
            student (Student): Student object
        Returns: Tuple (Boolean, error message)
        """
        return StudentValidator.validate_for_creation(student)
