import ttkbootstrap as ttk
from db import create_tables
from student_panel import StudentPanel
from admin_panel import AdminPanel
class ComplaintApp(ttk.Window):
    def __init__(self):
        super().__init__(themename="vapor")  # Vapor theme
        self.title("Complaint Management System")
        self.geometry("800x600")

        # Setup DB
        create_tables()

        # Show main menu
        self.show_main_menu()

    def clear_window(self):
        """Clear all widgets"""
        for widget in self.winfo_children():
            widget.destroy()

    def show_main_menu(self):
        self.clear_window()
        frame = ttk.Frame(self)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        title = ttk.Label(frame, text="Complaint Management System", font=("Helvetica", 20))
        title.grid(row=0, column=0, pady=20)

        student_btn = ttk.Button(frame, text="Student Panel", command=lambda: StudentPanel(self), bootstyle="primary")
        student_btn.grid(row=1, column=0, pady=10, ipadx=10, ipady=5)

        admin_btn = ttk.Button(frame, text="Admin Panel", command=lambda: AdminPanel(self), bootstyle="secondary")
        admin_btn.grid(row=2, column=0, pady=10, ipadx=10, ipady=5)

if __name__ == "__main__":
    app = ComplaintApp()
    app.mainloop()
