# Installation Guide

## Prerequisites

- Python 3.7+
- MySQL Server
- pip (Python package manager)

### Verify Installation

```bash
python --version
pip --version
mysql --version
```

## Step-by-Step Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Buzz123-hub/student-management-system.git
cd student-management-system
```

### 2. Create Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Create Database

#### Method 1: Using MySQL Command Line

```bash
mysql -u root -p < database/schema.sql
```

#### Method 2: Using MySQL Shell

```bash
mysql -u root -p
source /path/to/database/schema.sql
```

### 5. Configure Database Connection

Edit `config/database.py` and update:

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

## Troubleshooting

### "Access denied for user 'root'@'localhost'"
- Check MySQL username and password in `config/database.py`
- Verify credentials match your MySQL setup

### "Unknown database 'student_management_db'"
- Run the database schema: `mysql -u root -p < database/schema.sql`
- Make sure MySQL is running

### "Can't connect to MySQL server"
- Ensure MySQL Server is running
- Check if MySQL port 3306 is accessible

### Python module not found
- Run: `pip install -r requirements.txt`
- Verify virtual environment is activated

## Windows Specific Steps

1. Start MySQL from Services (services.msc)
2. Run Command Prompt as Administrator
3. Navigate to project directory
4. Run: `python main.py`

## macOS Specific Steps

```bash
brew install mysql
brew services start mysql
```

## Linux Specific Steps

```bash
sudo apt-get install mysql-server
sudo systemctl start mysql
```

## First Time Setup Checklist

- [ ] Python 3.7+ installed
- [ ] MySQL Server installed and running
- [ ] Repository cloned
- [ ] Virtual environment created and activated
- [ ] Dependencies installed
- [ ] Database created
- [ ] Database credentials configured
- [ ] Application started successfully

---

**For usage instructions, see USAGE.md**
