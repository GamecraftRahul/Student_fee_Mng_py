# 🎓 Student Fees Management System

<p align="center">

<img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white">
<img src="https://img.shields.io/badge/Tkinter-GUI-FFB000?style=for-the-badge">
<img src="https://img.shields.io/badge/MySQL-Database-4479A1?style=for-the-badge&logo=mysql&logoColor=white">
<img src="https://img.shields.io/badge/Desktop-Application-success?style=for-the-badge">
<img src="https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge">

</p>

---

# 📖 Overview

The **Student Fees Management System** is a desktop-based application developed using **Python**, **Tkinter**, and **MySQL** for educational institutes, schools, colleges, and coaching centers.

The system simplifies the management of student fee records by allowing administrators to add, update, delete, search, and manage student information with automatic fee balance calculation.

Its clean graphical interface combined with MySQL database integration makes fee management fast, reliable, and user-friendly.

---

# ✨ Key Features

## 👨‍🎓 Student Management

- Add New Student
- Update Student Information
- Delete Student Records
- Clear Input Fields
- Automatic Record Refresh

---

## 💰 Fee Management

- Total Fees Entry
- Paid Fees Entry
- Automatic Balance Calculation
- Remaining Fees Tracking
- Complete Fee Information Storage

---

## 🔍 Student Search

Search students using:

- Roll Number
- Student Name

Instant search results are displayed in the records table.

---

## 📋 Student Records

Display all student details including:

- Student ID
- Roll Number
- Name
- Course
- Total Fees
- Paid Fees
- Remaining Balance
- Contact Number
- Address

---

## 🖥️ Interactive Interface

- Modern Tkinter GUI
- Click-to-Edit Records
- Alternating Table Colors
- Scrollable Data Table
- Easy Navigation

---

# 🚀 Application Workflow

```text
Launch Application
        │
        ▼
Connect MySQL Database
        │
        ▼
Student Dashboard
        │
 ┌──────┼──────────────┐
 │      │              │
 ▼      ▼              ▼
Add   Search        View Records
 │      │              │
 ▼      ▼              ▼
Update Delete     Select Record
 │
 ▼
Automatic Balance Calculation
 │
 ▼
Save to Database
```

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Backend Development |
| Tkinter | Graphical User Interface |
| MySQL | Database Management |
| mysql-connector-python | Database Connectivity |
| ttk Treeview | Data Table |
| MessageBox | User Notifications |

---

# 📂 Project Structure

```text
Student_fee_Mng_py/
│
├── README.md
│
└── student fees management/
      │
      ├── student_fees_manag.py
      └── stud_fees_database.sql
```

---

# 🗄️ Database

The application uses **MySQL Database**.

Database Name:

```sql
student_fees_db
```

Main Table:

```text
students
```

The table stores:

- Student ID
- Roll Number
- Student Name
- Course
- Total Fees
- Paid Fees
- Balance Fees
- Contact Number
- Address

---

# ⚙️ Installation Guide

## 1️⃣ Clone Repository

```bash
git clone https://github.com/GamecraftRahul/Student_fee_Mng_py.git
```

---

## 2️⃣ Navigate to Project

```bash
cd Student_fee_Mng_py
```

---

## 3️⃣ Install Required Packages

```bash
pip install mysql-connector-python
```

Tkinter comes pre-installed with Python.

---

## 4️⃣ Import Database

Open MySQL Workbench or phpMyAdmin.

Import:

```text
stud_fees_database.sql
```

---

## 5️⃣ Configure Database

Open

```python
student_fees_manag.py
```

Modify the database configuration:

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_PASSWORD",
    "database": "student_fees_db"
}
```

---

## 6️⃣ Run Application

```bash
python student_fees_manag.py
```

---

# 📸 Application Modules

## 🏠 Dashboard

- Student Registration
- Fee Details
- Search Panel
- Records Table

---

## ➕ Add Student

Store:

- Roll Number
- Student Name
- Course
- Total Fees
- Paid Fees
- Contact
- Address

---

## ✏️ Update Student

Modify:

- Personal Information
- Course
- Fee Details
- Contact Information

---

## ❌ Delete Student

Remove any student record from the database with a single click.

---

## 🔍 Search Student

Search by:

- Roll Number
- Student Name

---

## 📊 Student Record Table

Displays all records in a professional table with:

- Scrollbars
- Alternate Row Colors
- Row Selection
- Editable Records

---

# 💡 Business Logic

The system automatically calculates:

```text
Balance Fees = Total Fees − Paid Fees
```

No manual calculation is required.

---

# 🎯 Project Highlights

- Simple & Clean GUI
- Automatic Fee Calculation
- CRUD Operations
- MySQL Database Integration
- Search Functionality
- Responsive Table View
- Easy Record Management
- User-Friendly Design
- Beginner Friendly Project

---

# 🔒 Current Validation

✔ Required Field Validation

✔ Numeric Fee Validation

✔ Database Error Handling

✔ Student Selection Validation

✔ Input Clearing

---

# 🚀 Future Enhancements

## 🤖 AI Features

- AI Fee Prediction
- Student Performance Analysis
- AI Scholarship Recommendation
- AI Defaulter Detection
- AI Report Generation
- Chatbot Support
- Voice-Based Student Search
- Smart Notifications

---

## ☁️ Cloud Features

- Cloud Database
- Online Student Portal
- Parent Login
- Teacher Dashboard
- Multi-Campus Support
- Cloud Backup
- Mobile Synchronization

---

## 💳 Payment Features

- Online Fee Payment
- UPI Integration
- QR Code Payment
- Razorpay Integration
- Stripe Integration
- Payment Receipt Generation
- Transaction History

---

## 📈 Reports

Generate:

- Daily Collection Report
- Monthly Collection Report
- Pending Fee Report
- Student Report
- Course-wise Report
- PDF Export
- Excel Export

---

# 📚 Learning Outcomes

This project demonstrates practical implementation of:

- Python Programming
- Tkinter GUI Development
- CRUD Operations
- MySQL Integration
- Database Connectivity
- Form Validation
- Table Management
- Event Handling
- Desktop Application Development

---

# 🔮 Future Scope

This application can evolve into a complete **College ERP System** by integrating:

- Student Attendance
- Library Management
- Hostel Management
- Payroll System
- Faculty Management
- Examination Module
- Result Management
- SMS Notifications
- Email Notifications
- Parent Portal
- Student Login
- Mobile Application
- AI Analytics Dashboard

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push your branch

```bash
git push origin feature-name
```

5. Create a Pull Request

---

# 📄 License

This project is developed for educational and learning purposes.

You are free to modify, improve, and extend the project.

---

# 👨‍💻 Author

**Rahul Kulkarni**

Python Developer • Database Enthusiast • AI & Software Development Learner

---

# 🌟 If You Like This Project

Please consider:

⭐ Starring the repository

🍴 Forking the project

🛠️ Contributing new features

📢 Sharing it with others

---

# 📬 Contact

For suggestions, improvements, or collaboration, feel free to open an Issue or Pull Request on GitHub.

---

<p align="center">

## 🚀 "Good software manages data. Great software simplifies people's work."

### ⭐ Happy Coding!

</p>
