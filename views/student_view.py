"""
Student View Module
Handles all user interface and display logic
"""

from utils.helpers import (
    print_header, print_subheader, print_success, print_error, print_info,
    print_warning, print_table, pause, get_menu_choice, confirm_action,
    clear_screen, truncate_string
)
from utils.validation import Validator
from models.student import Student
from controllers.student_controller import StudentController


class StudentView:
    """
    View for displaying and interacting with student data
    """

    @staticmethod
    def display_main_menu():
        clear_screen()
        print_header("Student Management System")
        print("\n1. Add New Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. View Reports")
        print("7. Exit")
        return get_menu_choice(7)

    @staticmethod
    def add_student_view():
        clear_screen()
        print_header("Add New Student")

        while True:
            first_name = input("First Name: ").strip()
            if Validator.validate_name(first_name):
                break

        while True:
            last_name = input("Last Name: ").strip()
            if Validator.validate_name(last_name):
                break

        while True:
            email = input("Email: ").strip()
            if Validator.validate_email(email):
                break

        while True:
            phone = input("Phone (optional): ").strip()
            if Validator.validate_phone(phone):
                break

        dob = None
        dob_input = input("Date of Birth (YYYY-MM-DD, optional): ").strip()
        if dob_input:
            valid, dob = Validator.validate_date_of_birth(dob_input)

        while True:
            enroll_date_input = input("Enrollment Date (YYYY-MM-DD): ").strip()
            valid, enroll_date = Validator.validate_date(enroll_date_input)
            if valid:
                break

        address = input("Address (optional): ").strip() or None
        city = input("City (optional): ").strip() or None
        state = input("State (optional): ").strip() or None

        postal_code = input("Postal Code (optional): ").strip() or None

        gpa = None
        gpa_input = input("GPA (0.0-4.0, optional): ").strip()
        if gpa_input:
            valid, gpa = Validator.validate_gpa(gpa_input)

        print("\nStatus: 1. Active  2. Inactive  3. Graduated")
        while True:
            status_choice = input("Select Status (1-3): ").strip()
            statuses = {1: 'Active', 2: 'Inactive', 3: 'Graduated'}
            if status_choice in ['1', '2', '3']:
                status = statuses[int(status_choice)]
                break

        student = Student(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone if phone else None,
            date_of_birth=dob,
            enrollment_date=enroll_date,
            address=address,
            city=city,
            state=state,
            postal_code=postal_code,
            gpa=gpa,
            status=status
        )

        print_subheader("Student Summary")
        print(f"Name: {student.get_full_name()}")
        print(f"Email: {student.email}")
        print(f"Status: {student.status}")

        if confirm_action("Create this student?"):
            success, message = StudentController.create_student(student)
            if success:
                print_success(message)
            else:
                print_error(message)
        else:
            print_info("Student creation cancelled.")

        pause()

    @staticmethod
    def view_all_students():
        clear_screen()
        print_header("All Students")

        students = StudentController.get_all_students()
        if not students:
            print_info("No students found in the system.")
        else:
            headers = ['ID', 'Name', 'Email', 'City', 'Status', 'GPA']
            rows = []
            for s in students:
                rows.append([
                    s['student_id'],
                    f"{s['first_name']} {s['last_name']}",
                    truncate_string(s['email'], 30),
                    s['city'] or 'N/A',
                    s['status'],
                    s['gpa'] or 'N/A'
                ])
            print_table(headers, rows)
            print_info(f"Total Students: {len(students)}")

        pause()

    @staticmethod
    def search_student_view():
        clear_screen()
        print_header("Search Student")

        print("\n1. Search by Name")
        print("2. Search by Email")
        print("3. Search by ID")
        print("4. Filter by Status")
        print("5. Filter by City")
        print("6. Back to Main Menu")

        choice = get_menu_choice(6)

        if choice == 1:
            name = input("\nEnter name to search: ").strip()
            if name:
                students = StudentController.search_students(name)
                StudentView.display_students_list(students)
        elif choice == 2:
            email = input("\nEnter email to search: ").strip()
            if email:
                students = StudentController.search_students(email)
                StudentView.display_students_list(students)
        elif choice == 3:
            student_id_input = input("\nEnter Student ID: ").strip()
            valid, student_id = Validator.validate_student_id(student_id_input)
            if valid:
                student = StudentController.get_student_by_id(student_id)
                if student:
                    StudentView.display_student_detail(student)
                else:
                    print_error("Student not found!")
        elif choice == 4:
            print("\nStatus: 1. Active  2. Inactive  3. Graduated")
            status_choice = get_menu_choice(3)
            statuses = {1: 'Active', 2: 'Inactive', 3: 'Graduated'}
            if status_choice in statuses:
                students = StudentController.get_students_by_status(statuses[status_choice])
                StudentView.display_students_list(students)
        elif choice == 5:
            city = input("\nEnter city name: ").strip()
            if city:
                students = StudentController.get_students_by_city(city)
                StudentView.display_students_list(students)

        pause()

    @staticmethod
    def display_students_list(students):
        if not students:
            print_info("No students found.")
        else:
            headers = ['ID', 'Name', 'Email', 'Phone', 'City', 'Status']
            rows = []
            for s in students:
                rows.append([
                    s['student_id'],
                    f"{s['first_name']} {s['last_name']}",
                    truncate_string(s['email'], 25),
                    s['phone'] or 'N/A',
                    s['city'] or 'N/A',
                    s['status']
                ])
            print_table(headers, rows)
            print_info(f"Total Results: {len(students)}")

    @staticmethod
    def display_student_detail(student):
        print_subheader(f"Student Details - {student['first_name']} {student['last_name']}")
        print(f"ID: {student['student_id']}")
        print(f"Email: {student['email']}")
        print(f"Phone: {student['phone'] or 'N/A'}")
        print(f"City: {student['city'] or 'N/A'}")
        print(f"GPA: {student['gpa'] or 'N/A'}")
        print(f"Status: {student['status']}")

    @staticmethod
    def update_student_view():
        clear_screen()
        print_header("Update Student")

        student_id_input = input("Enter Student ID to update: ").strip()
        valid, student_id = Validator.validate_student_id(student_id_input)

        if not valid:
            print_error("Invalid Student ID!")
            pause()
            return

        existing = StudentController.get_student_by_id(student_id)
        if not existing:
            print_error("Student not found!")
            pause()
            return

        StudentView.display_student_detail(existing)

        print_subheader("Enter New Information (press Enter to keep current value)")

        first_name = input(f"First Name [{existing['first_name']}]: ").strip()
        first_name = first_name if first_name else existing['first_name']

        last_name = input(f"Last Name [{existing['last_name']}]: ").strip()
        last_name = last_name if last_name else existing['last_name']

        email = input(f"Email [{existing['email']}]: ").strip()
        email = email if email else existing['email']

        phone = input(f"Phone [{existing['phone'] or 'N/A'}]: ").strip()
        phone = phone if phone else existing['phone']

        gpa = existing['gpa']
        gpa_input = input(f"GPA [{gpa or 'N/A'}]: ").strip()
        if gpa_input:
            valid, gpa_val = Validator.validate_gpa(gpa_input)
            if valid:
                gpa = gpa_val

        print("\nStatus: 1. Active  2. Inactive  3. Graduated")
        status = existing['status']
        status_input = input(f"Select Status [{status}]: ").strip()
        if status_input in ['1', '2', '3']:
            statuses = {1: 'Active', 2: 'Inactive', 3: 'Graduated'}
            status = statuses[int(status_input)]

        updated_student = Student(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            date_of_birth=existing['date_of_birth'],
            enrollment_date=existing['enrollment_date'],
            address=existing['address'],
            city=existing['city'],
            state=existing['state'],
            postal_code=existing['postal_code'],
            gpa=gpa,
            status=status
        )

        if confirm_action("Confirm update?"):
            success, message = StudentController.update_student(student_id, updated_student)
            if success:
                print_success(message)
            else:
                print_error(message)
        else:
            print_info("Update cancelled.")

        pause()

    @staticmethod
    def delete_student_view():
        clear_screen()
        print_header("Delete Student")

        student_id_input = input("Enter Student ID to delete: ").strip()
        valid, student_id = Validator.validate_student_id(student_id_input)

        if not valid:
            print_error("Invalid Student ID!")
            pause()
            return

        existing = StudentController.get_student_by_id(student_id)
        if not existing:
            print_error("Student not found!")
            pause()
            return

        StudentView.display_student_detail(existing)

        if confirm_action("⚠ Are you sure you want to delete this student? This action cannot be undone."):
            success, message = StudentController.delete_student(student_id)
            if success:
                print_success(message)
            else:
                print_error(message)
        else:
            print_info("Deletion cancelled.")

        pause()

    @staticmethod
    def view_reports():
        clear_screen()
        print_header("Reports & Statistics")

        stats = StudentController.get_student_statistics()

        if not stats:
            print_error("Unable to generate reports.")
            pause()
            return

        print_subheader("Overview")
        print(f"Total Students: {stats['total']}")

        if stats['by_status']:
            print_subheader("Students by Status")
            for status, count in stats['by_status'].items():
                percentage = (count / stats['total'] * 100) if stats['total'] > 0 else 0
                print(f"  {status}: {count} ({percentage:.1f}%)")

        print_subheader("GPA Statistics")
        print(f"  Average GPA: {stats['avg_gpa']}")
        print(f"  Highest GPA: {stats['max_gpa']}")
        print(f"  Lowest GPA: {stats['min_gpa']}")

        if stats['by_city']:
            print_subheader("Top 10 Cities by Student Count")
            for city, count in stats['by_city'].items():
                print(f"  {city}: {count} students")

        pause()

    @staticmethod
    def exit_application():
        clear_screen()
        print_header("Thank You!")
        print("\nThank you for using the Student Management System.")
        print("Goodbye!\n")
