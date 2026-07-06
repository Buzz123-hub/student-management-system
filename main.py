"""
Student Management System
Main entry point for the application
"""

from config.database import DatabaseConnection
from views.student_view import StudentView


def main():
    """
    Main application loop
    """
    # Initialize database connection
    DatabaseConnection.connect()

    while True:
        choice = StudentView.display_main_menu()

        if choice == 1:
            StudentView.add_student_view()
        elif choice == 2:
            StudentView.view_all_students()
        elif choice == 3:
            StudentView.search_student_view()
        elif choice == 4:
            StudentView.update_student_view()
        elif choice == 5:
            StudentView.delete_student_view()
        elif choice == 6:
            StudentView.view_reports()
        elif choice == 7:
            StudentView.exit_application()
            break

    # Close database connection
    DatabaseConnection.disconnect()


if __name__ == "__main__":
    main()
