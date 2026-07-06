# Student Management System

A comprehensive CRUD-based application for managing student records using Python and MySQL.

## Features

- ✅ Create, Read, Update, Delete (CRUD) student records
- ✅ MySQL database integration
- ✅ Search and filter students by various criteria
- ✅ Generate reports and statistics
- ✅ Input validation and error handling
- ✅ User-friendly CLI interface
- ✅ SQL injection prevention
- ✅ Comprehensive error handling

## Project Structure

```
student-management-system/
├── README.md
├── INSTALLATION.md
├── USAGE.md
├── QUICK_START.md
├── CONTRIBUTING.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── .env.example
├── main.py
├── config/
│   └── database.py
├── models/
│   └── student.py
├── controllers/
│   └── student_controller.py
├── views/
│   └── student_view.py
├── utils/
│   ├── validation.py
│   └── helpers.py
└── database/
    └── schema.sql
```

## Prerequisites

- Python 3.7+
- MySQL Server
- pip (Python package manager)

## Quick Installation

### 1. Clone the Repository
```bash
git clone https://github.com/Buzz123-hub/student-management-system.git
cd student-management-system
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Database
```bash
mysql -u root -p < database/schema.sql
```

### 5. Configure Database Connection
Edit `config/database.py` and update your MySQL credentials:
```python
DATABASE_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'your_password',
    'database': 'student_management_db'
}
```

### 6. Run the Application
```bash
python main.py
```

## Usage

Once you run the application, you'll see the main menu:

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

### Main Features

**1. Add New Student**
- Create new student records with validation
- Required fields: First Name, Last Name, Email, Enrollment Date
- Optional fields: Phone, DOB, Address, City, State, Postal Code, GPA

**2. View All Students**
- Display all student records in a formatted table
- Shows: ID, Name, Email, City, Status, GPA

**3. Search Student**
- Search by Name, Email, or Student ID
- Filter by Status (Active, Inactive, Graduated)
- Filter by City

**4. Update Student**
- Modify existing student information
- Keep or change any field (except ID)

**5. Delete Student**
- Remove student records with confirmation
- Prevents accidental deletion

**6. View Reports**
- Total number of students
- Students by status breakdown
- GPA statistics (average, min, max)
- Top cities by student count

## Database Schema

### Students Table
```sql
- student_id (INT, Primary Key, Auto-increment)
- first_name (VARCHAR(50))
- last_name (VARCHAR(50))
- email (VARCHAR(100), Unique)
- phone (VARCHAR(15))
- date_of_birth (DATE)
- enrollment_date (DATE)
- address (TEXT)
- city (VARCHAR(50))
- state (VARCHAR(50))
- postal_code (VARCHAR(10))
- gpa (DECIMAL(3, 2))
- status (ENUM: 'Active', 'Inactive', 'Graduated')
- created_at (TIMESTAMP)
- updated_at (TIMESTAMP)
```

## Validation Rules

- **Names**: Letters, spaces, hyphens, apostrophes only (max 50 chars)
- **Email**: Valid email format, must be unique (max 100 chars)
- **Phone**: Various formats (10-15 chars)
- **Dates**: YYYY-MM-DD format, cannot be in future
- **Date of Birth**: Student must be 16+ years old
- **GPA**: Between 0.0 and 4.0
- **Status**: Active, Inactive, or Graduated

## Security Features

✅ SQL injection prevention using parameterized queries
✅ Input validation and sanitization
✅ Email duplicate detection
✅ Data integrity checks
✅ Error handling and logging
✅ Database connection management

## Error Handling

The application includes comprehensive error handling for:
- Database connection failures
- Invalid input data
- Duplicate entries
- Missing records
- SQL errors
- File operations

## Project Architecture

### MVC Pattern Implementation

**Models** (`models/student.py`)
- Student class definition
- Data validation logic
- Business rules

**Controllers** (`controllers/student_controller.py`)
- CRUD operations
- Database interactions
- Business logic execution

**Views** (`views/student_view.py`)
- User interface
- Menu displays
- Input/output handling

**Configuration** (`config/database.py`)
- Database connection management
- Connection pooling
- Query execution methods

**Utilities** (`utils/`)
- Validation functions
- Helper functions
- Formatting utilities

## Sample Data

The database schema includes 5 sample students:
1. John Doe (GPA: 3.85)
2. Jane Smith (GPA: 3.92)
3. Michael Johnson (GPA: 3.65)
4. Emily Brown (GPA: 3.78)
5. David Wilson (GPA: 3.55)

## Troubleshooting

### Database Connection Error
```
✗ Error: Unable to connect to MySQL Server
```
**Solution**: Ensure MySQL is running and check credentials in `config/database.py`

### Unknown Database Error
```
✗ Error: Unknown database 'student_management_db'
```
**Solution**: Run `mysql -u root -p < database/schema.sql`

### Access Denied Error
```
✗ Error: Access denied for user 'root'@'localhost'
```
**Solution**: Check username and password in `config/database.py`

## File Descriptions

| File | Purpose |
|------|----------|
| `main.py` | Application entry point |
| `config/database.py` | Database configuration and connection |
| `models/student.py` | Student data model |
| `controllers/student_controller.py` | CRUD operations |
| `views/student_view.py` | User interface and menus |
| `utils/validation.py` | Input validation |
| `utils/helpers.py` | Helper and utility functions |
| `database/schema.sql` | Database schema and sample data |

## Requirements

```
mysql-connector-python==8.0.33
python-dotenv==1.0.0
```

## Future Enhancements

- [ ] Web-based GUI using Flask/Django
- [ ] Authentication and authorization system
- [ ] Advanced reporting and analytics
- [ ] Bulk import/export functionality
- [ ] Course and grade management
- [ ] Email notifications
- [ ] Performance optimization
- [ ] Data encryption

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Submit a pull request

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## License

This project is licensed under the MIT License - see [LICENSE](LICENSE) for details.

## Support & Documentation

- **Installation Guide**: [INSTALLATION.md](INSTALLATION.md)
- **Usage Guide**: [USAGE.md](USAGE.md)
- **Quick Start**: [QUICK_START.md](QUICK_START.md)
- **Contributing**: [CONTRIBUTING.md](CONTRIBUTING.md)

## Author

**Buzz123-hub**

---

**Last Updated**: July 2026  
**Version**: 1.0.0
