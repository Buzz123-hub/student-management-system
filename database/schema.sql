-- Create Database
CREATE DATABASE IF NOT EXISTS student_management_db;
USE student_management_db;

-- Create Students Table
CREATE TABLE IF NOT EXISTS students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15),
    date_of_birth DATE,
    enrollment_date DATE NOT NULL,
    address TEXT,
    city VARCHAR(50),
    state VARCHAR(50),
    postal_code VARCHAR(10),
    gpa DECIMAL(3, 2) CHECK (gpa >= 0.0 AND gpa <= 4.0),
    status ENUM('Active', 'Inactive', 'Graduated') DEFAULT 'Active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_email (email),
    INDEX idx_status (status),
    INDEX idx_name (last_name, first_name)
);

-- Create sample data
INSERT INTO students (first_name, last_name, email, phone, date_of_birth, enrollment_date, address, city, state, postal_code, gpa, status)
VALUES 
    ('John', 'Doe', 'john.doe@university.edu', '555-0101', '2005-03-15', '2023-09-01', '123 Main St', 'New York', 'NY', '10001', 3.85, 'Active'),
    ('Jane', 'Smith', 'jane.smith@university.edu', '555-0102', '2005-07-22', '2023-09-01', '456 Oak Ave', 'Boston', 'MA', '02101', 3.92, 'Active'),
    ('Michael', 'Johnson', 'michael.j@university.edu', '555-0103', '2004-11-08', '2023-09-01', '789 Pine Rd', 'Chicago', 'IL', '60601', 3.65, 'Active'),
    ('Emily', 'Brown', 'emily.brown@university.edu', '555-0104', '2005-01-30', '2023-09-01', '321 Elm St', 'Houston', 'TX', '77001', 3.78, 'Active'),
    ('David', 'Wilson', 'david.wilson@university.edu', '555-0105', '2004-05-12', '2023-09-01', '654 Maple Dr', 'Phoenix', 'AZ', '85001', 3.55, 'Active');
