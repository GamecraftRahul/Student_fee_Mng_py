-- Create Database
CREATE DATABASE IF NOT EXISTS student_fees_db;

-- Use Database
USE student_fees_db;

-- Create Table
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    roll_no VARCHAR(20) NOT NULL,
    name VARCHAR(100) NOT NULL,
    course VARCHAR(100),
    total_fees DECIMAL(10,2),
    paid_fees DECIMAL(10,2),
    balance_fees DECIMAL(10,2),
    contact VARCHAR(15),
    address TEXT
);

-- Insert Sample Data (10 Students)
INSERT INTO students (roll_no, name, course, total_fees, paid_fees, balance_fees, contact, address)
VALUES
('S001', 'Rahul Sharma', 'BCA', 50000.00, 30000.00, 20000.00, '9876543210', 'Latur, Maharashtra'),
('S002', 'Priya Patil', 'B.Sc IT', 55000.00, 55000.00, 0.00, '9823456789', 'Pune, Maharashtra'),
('S003', 'Amit Deshmukh', 'MBA', 90000.00, 60000.00, 30000.00, '9867541230', 'Mumbai, Maharashtra'),
('S004', 'Sneha Kulkarni', 'B.Com', 45000.00, 40000.00, 5000.00, '9988776655', 'Nagpur, Maharashtra'),
('S005', 'Rohit Pawar', 'BBA', 60000.00, 30000.00, 30000.00, '9778899001', 'Nashik, Maharashtra'),
('S006', 'Kavita More', 'MCA', 80000.00, 70000.00, 10000.00, '9090909090', 'Aurangabad, Maharashtra'),
('S007', 'Sameer Khan', 'B.Tech', 100000.00, 80000.00, 20000.00, '9012345678', 'Solapur, Maharashtra'),
('S008', 'Neha Jadhav', 'B.Sc', 40000.00, 20000.00, 20000.00, '9123456789', 'Kolhapur, Maharashtra'),
('S009', 'Vikas Patil', 'M.Sc', 70000.00, 65000.00, 5000.00, '9234567890', 'Sangli, Maharashtra'),
('S010', 'Pooja Gawande', 'BCA', 50000.00, 45000.00, 5000.00, '9345678901', 'Latur, Maharashtra');

-- ✅ Verify
SELECT * FROM students;
