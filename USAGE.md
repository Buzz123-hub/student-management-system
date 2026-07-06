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

### 2. View All Students

Displays a complete list of all students in the system with their details.

### 3. Search Student

Find students using various criteria:
- Search by Name
- Search by Email
- Search by ID
- Filter by Status
- Filter by City

### 4. Update Student

Modify existing student information by entering Student ID.

### 5. Delete Student

Remove a student record from the system permanently.

### 6. View Reports

Generate statistics including:
- Total students
- Students by status
- GPA statistics
- Top cities by enrollment

### 7. Exit

Safely close the application and disconnect from the database.

## Input Validation

All inputs are validated for:
- **Names**: Letters, spaces, hyphens, apostrophes only (max 50 characters)
- **Email**: Valid email format, must be unique (max 100 characters)
- **Phone**: Various formats supported (10-15 characters)
- **Dates**: YYYY-MM-DD format, cannot be in future
- **GPA**: 0.0 to 4.0 range
- **Status**: Active, Inactive, or Graduated

## Keyboard Shortcuts

- **Ctrl+C** - Force exit application
- **Type 'exit'** - Cancel current operation (in some prompts)

## Tips and Best Practices

1. Search before adding to avoid duplicates
2. Verify email addresses carefully
3. Use consistent city and state names
4. Update student status when they graduate
5. Regular backups of database

---

**For complete technical documentation, see README.md**
