# Usage Guide

## Starting the Application

```bash
python main.py
```

## Main Menu

Upon startup, you'll see the main menu with 7 options:

```
============================================================
          Student Management System
============================================================

1. Add New Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. View Reports
7. Exit
```

## Features and How to Use Them

### 1. Add New Student

Creates a new student record in the system.

**Steps:**
1. Select option 1 from main menu
2. Enter the following information:
   - First Name (required)
   - Last Name (required)
   - Email (required, must be unique)
   - Phone (optional)
   - Date of Birth (optional, format: YYYY-MM-DD)
   - Enrollment Date (required, format: YYYY-MM-DD)
   - Address (optional)
   - City (optional)
   - State (optional)
   - Postal Code (optional)
   - GPA (optional, 0.0-4.0)
   - Status (Active, Inactive, or Graduated)
3. Review the student summary
4. Confirm to create the student

**Example Input:**
```
First Name: John
Last Name: Doe
Email: john.doe@university.edu
Phone: 555-0123
Date of Birth: 2005-03-15
Enrollment Date: 2023-09-01
Address: 123 Main Street
City: New York
State: NY
Postal Code: 10001
GPA: 3.85
Status: 1 (Active)
```

### 2. View All Students

Displays a complete list of all students in the system.

**What You'll See:**
- Student ID
- Full Name
- Email Address
- City
- Status
- GPA
- Total count of students

### 3. Search Student

Find students using various criteria with 5 search options.

### 4. Update Student

Modify existing student information by entering Student ID.

### 5. Delete Student

Remove a student record from the system permanently.

### 6. View Reports

Generate statistics and reports about students including:
- Total students
- Students by status
- GPA statistics
- Top cities by enrollment

### 7. Exit

Safely close the application and disconnect from the database.

---

**For complete documentation, see USAGE.md file.**
