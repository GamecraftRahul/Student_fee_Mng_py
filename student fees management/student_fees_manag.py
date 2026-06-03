import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# ---------- DATABASE CONFIG ----------
DB_CONFIG = {
    "host": "localhost",
    "user": "root",        # Change this to your MySQL username
    "password": "RAHUL123",    # Change this to your MySQL password
    "database": "student_fees_db"
}

# ---------- DATABASE CONNECTION ----------
def connect_db():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")
        return None

# ---------- FUNCTIONS ----------
def add_student():
    roll = roll_no_var.get()
    name = name_var.get()
    course = course_var.get()
    total = total_fees_var.get()
    paid = paid_fees_var.get()
    contact = contact_var.get()
    address = address_txt.get("1.0", tk.END)

    if roll == "" or name == "":
        messagebox.showwarning("Input Error", "Roll No and Name are required!")
        return

    try:
        total = float(total)
        paid = float(paid)
        balance = total - paid
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers for fees.")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO students (roll_no, name, course, total_fees, paid_fees, balance_fees, contact, address)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        """, (roll, name, course, total, paid, balance, contact, address))
        conn.commit()
        conn.close()
        fetch_students()
        clear_fields()
        messagebox.showinfo("Success", "Student record added successfully!")

def fetch_students():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()
        table.delete(*table.get_children())
        for i, row in enumerate(rows):
            tag = 'even' if i % 2 == 0 else 'odd'
            table.insert("", tk.END, values=row, tags=(tag,))
        conn.close()

def clear_fields():
    roll_no_var.set("")
    name_var.set("")
    course_var.set("")
    total_fees_var.set("")
    paid_fees_var.set("")
    contact_var.set("")
    address_txt.delete("1.0", tk.END)

def delete_student():
    selected = table.focus()
    if not selected:
        messagebox.showwarning("Warning", "Please select a record to delete!")
        return
    data = table.item(selected)["values"]
    student_id = data[0]
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM students WHERE id=%s", (student_id,))
        conn.commit()
        conn.close()
        fetch_students()
        clear_fields()
        messagebox.showinfo("Deleted", "Record deleted successfully!")

def update_student():
    selected = table.focus()
    if not selected:
        messagebox.showwarning("Warning", "Select a record to update!")
        return

    data = table.item(selected)["values"]
    student_id = data[0]

    roll = roll_no_var.get()
    name = name_var.get()
    course = course_var.get()
    total = total_fees_var.get()
    paid = paid_fees_var.get()
    contact = contact_var.get()
    address = address_txt.get("1.0", tk.END)

    try:
        total = float(total)
        paid = float(paid)
        balance = total - paid
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers for fees.")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE students SET roll_no=%s, name=%s, course=%s,
            total_fees=%s, paid_fees=%s, balance_fees=%s, contact=%s, address=%s
            WHERE id=%s
        """, (roll, name, course, total, paid, balance, contact, address, student_id))
        conn.commit()
        conn.close()
        fetch_students()
        messagebox.showinfo("Updated", "Record updated successfully!")

def search_student():
    search_value = search_var.get()
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        query = "SELECT * FROM students WHERE name LIKE %s OR roll_no LIKE %s"
        cursor.execute(query, (f"%{search_value}%", f"%{search_value}%"))
        rows = cursor.fetchall()
        table.delete(*table.get_children())
        for i, row in enumerate(rows):
            tag = 'even' if i % 2 == 0 else 'odd'
            table.insert("", tk.END, values=row, tags=(tag,))
        conn.close()

# ---------- FUNCTION: FILL FIELDS ON CLICK ----------
def fill_fields(event):
    selected = table.focus()
    if not selected:
        return
    data = table.item(selected)["values"]
    if not data:
        return
    roll_no_var.set(data[1])
    name_var.set(data[2])
    course_var.set(data[3])
    total_fees_var.set(data[4])
    paid_fees_var.set(data[5])
    contact_var.set(data[7])
    address_txt.delete("1.0", tk.END)
    address_txt.insert(tk.END, data[8])

# ---------- GUI ----------
root = tk.Tk()
root.title("🎓 Student Fees Management System")
root.geometry("1350x700")
root.configure(bg="#eaf6ff")

title_label = tk.Label(root, text="Student Fees Management System",
                       font=("Poppins", 22, "bold"), bg="#1976d2", fg="white", pady=10)
title_label.pack(fill="x")

# Variables
roll_no_var = tk.StringVar()
name_var = tk.StringVar()
course_var = tk.StringVar()
total_fees_var = tk.StringVar()
paid_fees_var = tk.StringVar()
contact_var = tk.StringVar()
search_var = tk.StringVar()

# ---------- MAIN FRAMES ----------
left_frame = tk.LabelFrame(root, text="Student Information", bg="white",
                           font=("Poppins", 13, "bold"), padx=15, pady=10, relief="groove", bd=3)
left_frame.place(x=20, y=80, width=480, height=580)

right_frame = tk.LabelFrame(root, text="Student Records", bg="white",
                            font=("Poppins", 13, "bold"), padx=10, pady=5, relief="groove", bd=3)
right_frame.place(x=520, y=80, width=800, height=580)

# ---------- INPUT FIELDS ----------
labels = ["Roll No", "Name", "Course", "Total Fees", "Paid Fees", "Contact", "Address"]
for i, text in enumerate(labels):
    tk.Label(left_frame, text=text + ":", bg="white", font=("Poppins", 11)).grid(row=i, column=0, sticky="w", pady=5)

tk.Entry(left_frame, textvariable=roll_no_var, font=("Poppins", 10)).grid(row=0, column=1, pady=5)
tk.Entry(left_frame, textvariable=name_var, font=("Poppins", 10)).grid(row=1, column=1, pady=5)
tk.Entry(left_frame, textvariable=course_var, font=("Poppins", 10)).grid(row=2, column=1, pady=5)
tk.Entry(left_frame, textvariable=total_fees_var, font=("Poppins", 10)).grid(row=3, column=1, pady=5)
tk.Entry(left_frame, textvariable=paid_fees_var, font=("Poppins", 10)).grid(row=4, column=1, pady=5)
tk.Entry(left_frame, textvariable=contact_var, font=("Poppins", 10)).grid(row=5, column=1, pady=5)
address_txt = tk.Text(left_frame, width=23, height=3, font=("Poppins", 10))
address_txt.grid(row=6, column=1, pady=5)

# ---------- BUTTON FRAME ----------
btn_frame = tk.Frame(left_frame, bg="white")
btn_frame.grid(row=7, column=0, columnspan=2, pady=15)

def hover_in(e): e.widget.config(bg="#0d47a1")
def hover_out(e): e.widget.config(bg="#1976d2")

buttons = [
    ("Add", add_student, "#1976d2"),
    ("Update", update_student, "#0288d1"),
    ("Delete", delete_student, "#d32f2f"),
    ("Clear", clear_fields, "#455a64")
]

for i, (text, cmd, color) in enumerate(buttons):
    btn = tk.Button(btn_frame, text=text, command=cmd, bg=color, fg="white",
                    font=("Poppins", 10, "bold"), width=10, bd=0, relief="flat")
    btn.grid(row=0, column=i, padx=5)
    btn.bind("<Enter>", hover_in)
    btn.bind("<Leave>", hover_out)

# ---------- TABLE + SEARCH ----------
tk.Label(right_frame, text="Search:", bg="white", font=("Poppins", 10, "bold")).pack(anchor="w")
top_frame = tk.Frame(right_frame, bg="white")
top_frame.pack(anchor="w")

tk.Entry(top_frame, textvariable=search_var, font=("Poppins", 10), width=35).grid(row=0, column=0, padx=5)
tk.Button(top_frame, text="Search", command=search_student, bg="#1976d2", fg="white",
          font=("Poppins", 10, "bold"), width=10, bd=0, relief="flat").grid(row=0, column=1, padx=5)

# Scrollbars
scroll_x = tk.Scrollbar(right_frame, orient=tk.HORIZONTAL)
scroll_y = tk.Scrollbar(right_frame, orient=tk.VERTICAL)

columns = ("ID", "Roll No", "Name", "Course", "Total Fees", "Paid", "Balance", "Contact", "Address")
table = ttk.Treeview(right_frame, columns=columns, show="headings",
                     xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
scroll_x.config(command=table.xview)
scroll_y.config(command=table.yview)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=110, anchor="center")

style = ttk.Style()
style.configure("Treeview", font=("Poppins", 10), rowheight=25)
style.map('Treeview', background=[('selected', '#64b5f6')])
table.tag_configure('odd', background='#f9f9f9')
table.tag_configure('even', background='white')

table.pack(fill="both", expand=True, padx=5, pady=5)
table.bind("<ButtonRelease-1>", fill_fields)

fetch_students()
root.mainloop()
