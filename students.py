import tkinter as tk
from tkinter import messagebox, ttk
import db

def manage_students():
    win = tk.Toplevel()
    win.title("Manage Students")
    win.geometry("600x400")

    # ---------- Form Section ----------
    tk.Label(win, text="Student Name:").grid(row=0, column=0, padx=10, pady=10)
    entry_name = tk.Entry(win, width=30)
    entry_name.grid(row=0, column=1, padx=10, pady=10)

    tk.Label(win, text="Age:").grid(row=1, column=0, padx=10, pady=10)
    entry_age = tk.Entry(win, width=30)
    entry_age.grid(row=1, column=1, padx=10, pady=10)

    tk.Label(win, text="Room No:").grid(row=2, column=0, padx=10, pady=10)
    entry_room = tk.Entry(win, width=30)
    entry_room.grid(row=2, column=1, padx=10, pady=10)

    # ---------- Functions ----------
    def add_student():
        name = entry_name.get()
        age = entry_age.get()
        room = entry_room.get()

        if name == "" or age == "" or room == "":
            messagebox.showwarning("Input Error", "All fields are required!")
            return

        conn = db.get_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO students (name, age, room) VALUES (?, ?, ?)", (name, age, room))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Student added successfully!")
        show_students()

    def delete_student():
        selected_item = tree.selection()
        if not selected_item:
            messagebox.showwarning("Delete Error", "Please select a student to delete.")
            return

        student_id = tree.item(selected_item)['values'][0]
        conn = db.get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM students WHERE id = ?", (student_id,))
        conn.commit()
        conn.close()
        messagebox.showinfo("Deleted", "Student record deleted successfully!")
        show_students()

    def show_students():
        for row in tree.get_children():
            tree.delete(row)

        conn = db.get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM students")
        rows = cur.fetchall()
        conn.close()

        for row in rows:
            tree.insert("", tk.END, values=row)

    # ---------- Buttons ----------
    tk.Button(win, text="Add Student", command=add_student).grid(row=3, column=0, pady=10)
    tk.Button(win, text="Delete Student", command=delete_student).grid(row=3, column=1, pady=10)

    # ---------- Table ----------
    cols = ("ID", "Name", "Age", "Room")
    tree = ttk.Treeview(win, columns=cols, show="headings")
    for col in cols:
        tree.heading(col, text=col)
        tree.column(col, width=100)
    tree.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

    show_students()
