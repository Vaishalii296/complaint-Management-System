import pptx
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

# Create presentation object
prs = pptx.Presentation()

# Layouts
layout_title = prs.slide_layouts[0]      # Title slide
layout_content = prs.slide_layouts[1]    # Title + content

# --- Slide 1: Title ---
slide = prs.slides.add_slide(layout_title)
slide.shapes.title.text = "Complaint Management System"
slide.placeholders[1].text = "By Vaishali Rajput"

# --- Slide 2: Problem Statement ---
slide = prs.slides.add_slide(layout_content)
slide.shapes.title.text = "Problem Statement"
content = slide.placeholders[1]
content.text = "- Need for tracking student complaints efficiently\n- Separate roles for Student and Admin\n- Easy submission, update, and management of complaints"

# --- Slide 3: Technologies ---
slide = prs.slides.add_slide(layout_content)
slide.shapes.title.text = "Technologies Used"
content = slide.placeholders[1]
content.text = "- Python 3.x\n- Tkinter + ttkbootstrap (Vapor theme)\n- SQLite3 database\n- hashlib for password hashing\n- CSV module for export functionality"

# --- Slide 4: Student Panel ---
slide = prs.slides.add_slide(layout_content)
slide.shapes.title.text = "Student Panel Features"
content = slide.placeholders[1]
content.text = "- Register and login securely\n- Submit complaints with category & description\n- View list of submitted complaints\n- Logout functionality"
# Add screenshot (update path to your screenshot)
try:
    slide.shapes.add_picture("screenshots/student_panel.png", Inches(1), Inches(3), width=Inches(6))
except:
    print("Student panel screenshot not found, skipping image.")

# --- Slide 5: Admin Panel ---
slide = prs.slides.add_slide(layout_content)
slide.shapes.title.text = "Admin Panel Features"
content = slide.placeholders[1]
content.text = "- Login with hashed password\n- View all student complaints\n- Filter and search complaints\n- Update or delete complaints\n- Export complaints to CSV\n- View complaint details\n- Logout functionality"
# Add screenshot (update path to your screenshot)
try:
    slide.shapes.add_picture("screenshots/admin_panel.png", Inches(1), Inches(3), width=Inches(6))
except:
    print("Admin panel screenshot not found, skipping image.")

# --- Slide 6: Demo & Conclusion ---
slide = prs.slides.add_slide(layout_content)
slide.shapes.title.text = "Demo & Conclusion"
content = slide.placeholders[1]
content.text = "- Workflow: Student submits → Admin manages\n- Highlights key features and benefits\n- Future improvements: Notification system, analytics dashboard"
# Add screenshot/diagram
try:
    slide.shapes.add_picture("screenshots/workflow.png", Inches(1), Inches(3), width=Inches(6))
except:
    print("Workflow screenshot not found, skipping image.")

# --- Save Presentation ---
prs.save("Complaint_Management_System_Presentation.pptx")
print("Presentation created successfully!")
