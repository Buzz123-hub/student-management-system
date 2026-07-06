"""
Student Controller Module
Handles all CRUD operations for student records
"""

from config.database import DatabaseConnection
from models.student import Student


class StudentController:
    """
    Controller for managing student operations
    """

    @staticmethod
    def create_student(student):
        """
        Create a new student record
        """
        try:
            query = "SELECT * FROM students WHERE email = %s"
            existing = DatabaseConnection.fetch_one(query, (student.email,))
            if existing:
                return False, "Email already exists in the system!"

            query = """
            INSERT INTO students 
            (first_name, last_name, email, phone, date_of_birth, enrollment_date, 
             address, city, state, postal_code, gpa, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            params = (
                student.first_name, student.last_name, student.email, student.phone,
                student.date_of_birth, student.enrollment_date, student.address,
                student.city, student.state, student.postal_code, student.gpa, student.status
            )

            if DatabaseConnection.execute_query(query, params):
                return True, "Student created successfully!"
            return False, "Failed to create student"
        except Exception as e:
            return False, f"Error creating student: {str(e)}"

    @staticmethod
    def get_all_students():
        try:
            query = "SELECT * FROM students ORDER BY last_name, first_name"
            results = DatabaseConnection.fetch_query(query)
            return results if results else []
        except Exception as e:
            print(f"Error retrieving students: {str(e)}")
            return []

    @staticmethod
    def get_student_by_id(student_id):
        try:
            query = "SELECT * FROM students WHERE student_id = %s"
            result = DatabaseConnection.fetch_one(query, (student_id,))
            return result
        except Exception as e:
            print(f"Error retrieving student: {str(e)}")
            return None

    @staticmethod
    def search_students(search_term):
        try:
            query = """
            SELECT * FROM students 
            WHERE first_name LIKE %s OR last_name LIKE %s OR email LIKE %s
            ORDER BY last_name, first_name
            """
            search_pattern = f"%{search_term}%"
            results = DatabaseConnection.fetch_query(query, (search_pattern, search_pattern, search_pattern))
            return results if results else []
        except Exception as e:
            print(f"Error searching students: {str(e)}")
            return []

    @staticmethod
    def get_students_by_status(status):
        try:
            query = "SELECT * FROM students WHERE status = %s ORDER BY last_name, first_name"
            results = DatabaseConnection.fetch_query(query, (status,))
            return results if results else []
        except Exception as e:
            print(f"Error retrieving students by status: {str(e)}")
            return []

    @staticmethod
    def get_students_by_city(city):
        try:
            query = "SELECT * FROM students WHERE city = %s ORDER BY last_name, first_name"
            results = DatabaseConnection.fetch_query(query, (city,))
            return results if results else []
        except Exception as e:
            print(f"Error retrieving students by city: {str(e)}")
            return []

    @staticmethod
    def update_student(student_id, student):
        try:
            existing = StudentController.get_student_by_id(student_id)
            if not existing:
                return False, "Student not found!"

            query = "SELECT * FROM students WHERE email = %s AND student_id != %s"
            duplicate = DatabaseConnection.fetch_one(query, (student.email, student_id))
            if duplicate:
                return False, "Email already exists for another student!"

            query = """
            UPDATE students 
            SET first_name = %s, last_name = %s, email = %s, phone = %s, 
                date_of_birth = %s, enrollment_date = %s, address = %s, 
                city = %s, state = %s, postal_code = %s, gpa = %s, status = %s
            WHERE student_id = %s
            """
            params = (
                student.first_name, student.last_name, student.email, student.phone,
                student.date_of_birth, student.enrollment_date, student.address,
                student.city, student.state, student.postal_code, student.gpa, student.status,
                student_id
            )

            if DatabaseConnection.execute_query(query, params):
                return True, "Student updated successfully!"
            return False, "Failed to update student"
        except Exception as e:
            return False, f"Error updating student: {str(e)}"

    @staticmethod
    def delete_student(student_id):
        try:
            existing = StudentController.get_student_by_id(student_id)
            if not existing:
                return False, "Student not found!"

            query = "DELETE FROM students WHERE student_id = %s"
            if DatabaseConnection.execute_query(query, (student_id,)):
                return True, "Student deleted successfully!"
            return False, "Failed to delete student"
        except Exception as e:
            return False, f"Error deleting student: {str(e)}"

    @staticmethod
    def get_total_students():
        try:
            query = "SELECT COUNT(*) as total FROM students"
            result = DatabaseConnection.fetch_one(query)
            return result['total'] if result else 0
        except Exception as e:
            print(f"Error counting students: {str(e)}")
            return 0

    @staticmethod
    def get_student_statistics():
        try:
            stats = {}

            query = "SELECT COUNT(*) as total FROM students"
            result = DatabaseConnection.fetch_one(query)
            stats['total'] = result['total'] if result else 0

            query = "SELECT status, COUNT(*) as count FROM students GROUP BY status"
            results = DatabaseConnection.fetch_query(query)
            stats['by_status'] = {r['status']: r['count'] for r in results} if results else {}

            query = "SELECT AVG(gpa) as avg_gpa FROM students WHERE gpa IS NOT NULL"
            result = DatabaseConnection.fetch_one(query)
            stats['avg_gpa'] = round(result['avg_gpa'], 2) if result and result['avg_gpa'] else 0

            query = "SELECT MAX(gpa) as max_gpa, MIN(gpa) as min_gpa FROM students WHERE gpa IS NOT NULL"
            result = DatabaseConnection.fetch_one(query)
            stats['max_gpa'] = result['max_gpa'] if result else 0
            stats['min_gpa'] = result['min_gpa'] if result else 0

            query = "SELECT city, COUNT(*) as count FROM students WHERE city IS NOT NULL GROUP BY city ORDER BY count DESC LIMIT 10"
            results = DatabaseConnection.fetch_query(query)
            stats['by_city'] = {r['city']: r['count'] for r in results} if results else {}

            return stats
        except Exception as e:
            print(f"Error getting statistics: {str(e)}")
            return {}
