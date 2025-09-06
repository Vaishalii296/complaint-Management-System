# student_panel.py
import ttkbootstrap as ttk
from tkinter import messagebox
from db import get_connection, hash_password

class StudentPanel:
    def __init__(self, app):
        self.app = app
        self.show_student_login()

    def show_student_login(self):
        """Student login screen"""
        self.app.clear_window()

        frame = ttk.Frame(self.app)
        frame.pack(pady=100)

        title = ttk.Label(frame, text="Student Login", font=("Helvetica", 18))
        title.grid(row=0, column=0, columnspan=2, pady=10)

        ttk.Label(frame, text="Email:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.email_entry = ttk.Entry(frame)
        self.email_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Password:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.password_entry = ttk.Entry(frame, show="*")
        self.password_entry.grid(row=2, column=1, padx=5, pady=5)

        login_btn = ttk.Button(frame, text="Login", bootstyle="success", command=self.check_student_login)
        login_btn.grid(row=3, column=0, columnspan=2, pady=10)

        register_btn = ttk.Button(frame, text="Register", bootstyle="info", command=self.show_register)
        register_btn.grid(row=4, column=0, columnspan=2)

        back_btn = ttk.Button(frame, text="Back", bootstyle="secondary", command=self.app.show_main_menu)
        back_btn.grid(row=5, column=0, columnspan=2)

    def check_student_login(self):
        """Verify student credentials"""
        email = self.email_entry.get().strip()
        password = self.password_entry.get().strip()

        if not email or not password:
            messagebox.showerror("Error", "All fields are required")
            return

        conn = get_connection()
        cursor = conn.cursor()

        password_hash = hash_password(password)

        cursor.execute("SELECT * FROM students WHERE email=? AND password=?", (email, password_hash))
        student = cursor.fetchone()
        conn.close()

        if student:
            # Store student_id for complaints tracking
            self.student_id = student[0]
            messagebox.showinfo("Success", "Login Successful!")
            self.show_student_dashboard()
        else:
            messagebox.showerror("Error", "Invalid Email or Password")

    def show_register(self):
        """Student registration screen"""
        self.app.clear_window()

        frame = ttk.Frame(self.app)
        frame.pack(pady=100)

        title = ttk.Label(frame, text="Student Registration", font=("Helvetica", 18))
        title.grid(row=0, column=0, columnspan=2, pady=10)

        ttk.Label(frame, text="Name:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.reg_name = ttk.Entry(frame)
        self.reg_name.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Email:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.reg_email = ttk.Entry(frame)
        self.reg_email.grid(row=2, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Password:").grid(row=3, column=0, padx=5, pady=5, sticky="e")
        self.reg_password = ttk.Entry(frame, show="*")
        self.reg_password.grid(row=3, column=1, padx=5, pady=5)

        register_btn = ttk.Button(frame, text="Register", bootstyle="success", command=self.register_student)
        register_btn.grid(row=4, column=0, columnspan=2, pady=10)

        back_btn = ttk.Button(frame, text="Back", bootstyle="secondary", command=self.show_student_login)
        back_btn.grid(row=5, column=0, columnspan=2)

    def register_student(self):
        """Save student into DB"""
        name = self.reg_name.get().strip()
        email = self.reg_email.get().strip()
        password = self.reg_password.get().strip()

        if not name or not email or not password:
            messagebox.showerror("Error", "All fields are required!")
            return

        conn = get_connection()
        cursor = conn.cursor()

        # Check if email already exists
        cursor.execute("SELECT * FROM students WHERE email=?", (email,))
        if cursor.fetchone():
            messagebox.showerror("Error", "Email already registered!")
            conn.close()
            return

        hashed_pw = hash_password(password)
        cursor.execute("INSERT INTO students (name, email, password) VALUES (?, ?, ?)", 
                       (name, email, hashed_pw))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Registration successful! Please login.")
        self.show_student_login()

    def show_student_dashboard(self):
        """Student Dashboard"""
        self.app.clear_window()

        frame = ttk.Frame(self.app)
        frame.pack(fill="both", expand=True, padx=20, pady=20)

        title = ttk.Label(frame, text="Student Dashboard", font=("Helvetica", 18))
        title.pack(pady=10)

        # Complaint Submission
        form_frame = ttk.LabelFrame(frame, text="Submit a Complaint", padding=10)
        form_frame.pack(fill="x", pady=10)

        ttk.Label(form_frame, text="Category:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.category_entry = ttk.Entry(form_frame, width=30)
        self.category_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(form_frame, text="Description:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.desc_entry = ttk.Entry(form_frame, width=50)
        self.desc_entry.grid(row=1, column=1, padx=5, pady=5)

        submit_btn = ttk.Button(form_frame, text="Submit", bootstyle="success", command=self.submit_complaint)
        submit_btn.grid(row=2, column=0, columnspan=2, pady=10)

        # Complaint List
        table_frame = ttk.LabelFrame(frame, text="My Complaints", padding=10)
        table_frame.pack(fill="both", expand=True, pady=10)

        self.tree = ttk.Treeview(table_frame, columns=("ID", "Category", "Description", "Status", "Created At"), show="headings", height=10)
        self.tree.pack(fill="both", expand=True)

        self.tree.heading("ID", text="ID")
        self.tree.heading("Category", text="Category")
        self.tree.heading("Description", text="Description")
        self.tree.heading("Status", text="Status")
        self.tree.heading("Created At", text="Created At")

        self.tree.column("ID", width=50)
        self.tree.column("Category", width=100)
        self.tree.column("Description", width=200)
        self.tree.column("Status", width=100)
        self.tree.column("Created At", width=150)

        refresh_btn = ttk.Button(frame, text="Refresh", bootstyle="secondary", command=self.load_my_complaints)
        refresh_btn.pack(pady=5)

        logout_btn = ttk.Button(frame, text="Logout", bootstyle="danger", command=self.app.show_main_menu)
        logout_btn.pack(pady=5)

        # Load initial complaints
        self.load_my_complaints()

    def submit_complaint(self):
        """Submit a new complaint"""
        category = self.category_entry.get().strip()
        description = self.desc_entry.get().strip()

        if not category or not description:
            messagebox.showerror("Error", "All fields are required")
            return

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
        "INSERT INTO complaints (student_id, category, description, status, created_at) VALUES (?, ?, ?, 'Pending', datetime('now'))",
        (self.student_id, category, description)
        )
        conn.commit()
        conn.close()

    # Show success message
        messagebox.showinfo("Success", "Complaint submitted successfully")

    # Clear the entry fields
        self.category_entry.delete(0, "end")
        self.desc_entry.delete(0, "end")

    # Refresh the complaints table
        self.load_my_complaints()


    def load_my_complaints(self):
        """Fetch and display student complaints"""
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, category, description, status, created_at FROM complaints WHERE student_id=?",
            (self.student_id,)
        )
        rows = cursor.fetchall()
        conn.close()

        for r in rows:
            self.tree.insert("", "end", values=r)
