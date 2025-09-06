import ttkbootstrap as ttk
from tkinter import messagebox, filedialog
from db import get_connection, hash_password
import csv

class AdminPanel:
    def __init__(self, app):
        self.app = app
        self.show_admin_login()

    def show_admin_login(self):
        """Admin login screen"""
        self.app.clear_window()

        frame = ttk.Frame(self.app)
        frame.pack(pady=100)

        title = ttk.Label(frame, text="Admin Login", font=("Helvetica", 18))
        title.grid(row=0, column=0, columnspan=2, pady=10)

        ttk.Label(frame, text="Username:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.username_entry = ttk.Entry(frame)
        self.username_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Password:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.password_entry = ttk.Entry(frame, show="*")
        self.password_entry.grid(row=2, column=1, padx=5, pady=5)

        login_btn = ttk.Button(frame, text="Login", bootstyle="success", command=self.check_admin_login)
        login_btn.grid(row=3, column=0, columnspan=2, pady=10)

        back_btn = ttk.Button(frame, text="Back", bootstyle="secondary", command=self.app.show_main_menu)
        back_btn.grid(row=4, column=0, columnspan=2)

    def check_admin_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        conn = get_connection()
        cursor = conn.cursor()
        password_hash = hash_password(password)
        cursor.execute("SELECT * FROM admin WHERE username=? AND password=?", (username, password_hash))
        admin = cursor.fetchone()
        conn.close()

        if admin:
            self.show_admin_dashboard()
        else:
            messagebox.showerror("Error", "Invalid credentials")

    def show_admin_dashboard(self):
        self.app.clear_window()
        frame = ttk.Frame(self.app)
        frame.pack(fill="both", expand=True, padx=20, pady=20)

        title = ttk.Label(frame, text="Admin Dashboard", font=("Helvetica", 18))
        title.pack(pady=10)

        # 🔍 Search & Filter Panel
        filter_frame = ttk.Frame(frame)
        filter_frame.pack(pady=10, fill="x")

        ttk.Label(filter_frame, text="Filter by Status:").grid(row=0, column=0, padx=5)
        self.status_filter = ttk.Combobox(filter_frame, values=["All", "Pending", "In Progress", "Resolved"], state="readonly")
        self.status_filter.current(0)
        self.status_filter.grid(row=0, column=1, padx=5)

        ttk.Label(filter_frame, text="Search:").grid(row=0, column=2, padx=5)
        self.search_entry = ttk.Entry(filter_frame, width=25)
        self.search_entry.grid(row=0, column=3, padx=5)

        search_btn = ttk.Button(filter_frame, text="Apply", bootstyle="primary", command=self.load_complaints)
        search_btn.grid(row=0, column=4, padx=5)

        clear_btn = ttk.Button(filter_frame, text="Clear", bootstyle="secondary", command=self.clear_filters)
        clear_btn.grid(row=0, column=5, padx=5)

        # Complaints Table
        self.tree = ttk.Treeview(frame, columns=("ID", "StudentID", "Category", "Description", "Status", "Date"), show="headings", height=15)
        self.tree.pack(fill="both", expand=True)

        for col in ("ID", "StudentID", "Category", "Description", "Status", "Date"):
            self.tree.heading(col, text=col)

        self.tree.column("ID", width=50)
        self.tree.column("StudentID", width=80)
        self.tree.column("Category", width=100)
        self.tree.column("Description", width=200)
        self.tree.column("Status", width=100)
        self.tree.column("Date", width=150)

        # Buttons
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=10)

        update_btn = ttk.Button(btn_frame, text="Update Status", bootstyle="info", command=self.update_status)
        update_btn.grid(row=0, column=0, padx=10)

        delete_btn = ttk.Button(btn_frame, text="Delete Complaint", bootstyle="danger", command=self.delete_complaint)
        delete_btn.grid(row=0, column=1, padx=10)

        view_btn = ttk.Button(btn_frame, text="View Details", bootstyle="primary", command=self.view_complaint_details)
        view_btn.grid(row=0, column=2, padx=10)

        export_btn = ttk.Button(btn_frame, text="Export CSV", bootstyle="success", command=self.export_complaints)
        export_btn.grid(row=0, column=3, padx=10)

        logout_btn = ttk.Button(btn_frame, text="Logout", bootstyle="secondary", command=self.app.show_main_menu)
        logout_btn.grid(row=0, column=4, padx=10)

        self.load_complaints()

    def load_complaints(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        status_filter = self.status_filter.get() if hasattr(self, "status_filter") else "All"
        keyword = self.search_entry.get() if hasattr(self, "search_entry") else ""

        query = "SELECT * FROM complaints WHERE 1=1"
        params = []

        if status_filter != "All":
            query += " AND status=?"
            params.append(status_filter)

        if keyword:
            query += " AND (category LIKE ? OR description LIKE ?)"
            params.extend([f"%{keyword}%", f"%{keyword}%"])

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()

        for r in rows:
            self.tree.insert("", "end", values=r)

    def clear_filters(self):
        self.status_filter.current(0)
        self.search_entry.delete(0, "end")
        self.load_complaints()

    # Step 1: Update Status
    def update_status(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a complaint to update.")
            return

        complaint_id = self.tree.item(selected_item, "values")[0]

    # Remove previous update frame if exists
        if hasattr(self, "update_frame") and self.update_frame.winfo_exists():
            self.update_frame.destroy()

    # Inline frame for status update
        self.update_frame = ttk.Frame(self.app)
        self.update_frame.pack(pady=10)

        ttk.Label(self.update_frame, text="Select New Status:", font=("Helvetica", 12)).grid(row=0, column=0, padx=5, pady=5)
        status_var = ttk.StringVar()
        status_combo = ttk.Combobox(self.update_frame, textvariable=status_var, 
                                values=["Pending", "In Progress", "Resolved"], state="readonly")
        status_combo.current(0)
        status_combo.grid(row=0, column=1, padx=5, pady=5)

        def save_status():
            new_status = status_var.get()
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("UPDATE complaints SET status=? WHERE id=?", (new_status, complaint_id))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Status updated successfully!")
            self.update_frame.destroy()
            self.load_complaints()

        ttk.Button(self.update_frame, text="Save", bootstyle="success", command=save_status).grid(row=1, column=0, columnspan=2, pady=5)

    # Step 2: Delete Complaint
    def delete_complaint(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a complaint to delete.")
            return

        complaint_id = self.tree.item(selected_item, "values")[0]
        confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete this complaint?")
        if confirm:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM complaints WHERE id=?", (complaint_id,))
            conn.commit()
            conn.close()
            self.load_complaints()
            messagebox.showinfo("Deleted", "Complaint deleted successfully.")

    # Step 3: View Complaint Details
    def view_complaint_details(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a complaint to view.")
            return

        values = self.tree.item(selected_item, "values")
        details = f"""
Complaint ID: {values[0]}
Student ID: {values[1]}
Category: {values[2]}
Description: {values[3]}
Status: {values[4]}
Date: {values[5]}
"""
        messagebox.showinfo("Complaint Details", details)

    # Step 4: Export Complaints
    def export_complaints(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".csv", 
                                                 filetypes=[("CSV files", "*.csv")],
                                                 title="Save Complaints As")
        if not file_path:
            return

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM complaints")
        rows = cursor.fetchall()
        conn.close()

        with open(file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "StudentID", "Category", "Description", "Status", "Date"])
            writer.writerows(rows)

        messagebox.showinfo("Exported", f"Complaints exported to {file_path}")
