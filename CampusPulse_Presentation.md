# CampusPulse: Next-Gen Student Management System
### Department of Statistics & Data Science | MDS273 - Full Stack Web Development
**Presented By:** [Your Name]  
**Register Number:** [Your Register Number]

---

## Slide 1: Introduction
**Project Title:** CampusPulse  
**Overview:**  
CampusPulse is a comprehensive web-based application designed to streamline the recording, management, and tracking of student details and their academic achievements. 

**Core Philosophy:**  
Moving beyond simple data entry, CampusPulse offers a "Midnight Glassmorphism" interface—a modern, professional, and secure environment for managing sensitive academic records.

---

## Slide 2: Project Objectives
This project was built to satisfy two core academic requirements:

1.  **Full Stack Web Development (FSWD):**
    *   To build a responsive, interactive web application using the **Python Django Framework**.
    *   To implement secure **User Authentication**.
    *   To manage media files (proofs of achievements) effectively.

2.  **Database Technologies (DBT):**
    *   To demonstrate proficiency in **SQL (MySQL)** for structured data.
    *   To execute complex **CRUD Operations**, **Filtering**, and **Aggregations**.

---

## Slide 3: System Architecture
The project follows a modular "Model-View-Template" (MVT) architecture, strictly organized according to professional standards.

*   **Backend:** Python 3.12 + Django 6.0
*   **Database (SQL):** MySQL (Primary storage for Student Registry)
*   **Frontend:** HTML5, Bootstrap 5, Custom CSS (Glassmorphism Theme)
*   **Version Control:** Git & GitHub (Managed via `.gitignore`)

**Folder Structure (Teacher's Format):**
*   `edutrack_project/` (Configuration "Brain")
*   `students/` (Application Logic "Worker")
*   `templates/students/` (HTML Views)
*   `static/{css,js,images}/` (Assets)
*   `media/` (User Uploads)

---

## Slide 4: Database Schema (SQL)
*Meets Evaluation Rubrics: 10 Marks*

**1. Student Table** (4 Marks)
*   **Primary Key:** `id` (Auto-increment)
*   **Fields:** Name, Email, Register Number (Unique), Course, Batch, Department.
*   **Status:** Active / Inactive
*   **Timestamps:** Created At

**2. Achievement Table** (4 Marks)
*   **Foreign Key:** Linked to `Student` (On Delete: Cascade)
*   **Fields:** Title, Description, Date, Impact Score.
*   **Proof:** File/Image Upload field.
*   **Status:** Pending / Approved / Rejected

**3. Category Table** (2 Marks)
*   **Fields:** Name (e.g., Technical, Sports), Description.

---

## Slide 5: SQL Integration & DBT Menu Program
*Meets DBT Submission Requirements*

**The Menu-Driven Program (`mysql_menu_crud.py`):**
A standalone Python terminal application that allows the department to manage records without the web interface.

**Capabilities:**
1.  **Full CRUD:** Create, Read, Update, Delete functionality in the terminal.
2.  **Aggregations:** 
    *   *Count of Students per Department*
    *   *Total Count of Achievements*
3.  **Filtering:** 
    *   *Find all students in a specific department*
    *   *Find all 'Approved' achievements*

---

## Slide 6: Core Web Functionalities
*Meets Evaluation Rubrics: 35 Marks*

**1. Dashboard:**  
A real-time "Pulse Terminal" displaying key metrics: Total Students, Active Sessions, and Pending Reviews using Django Aggregates.

**2. Student Registry:**  
A unique, vertical-list interface sorted alphabetically. It allows for quick searching by Name, Register Number, or Department.

**3. Achievement Timeline:**  
A detailed profile view for each student, showing their achievements in a chronological timeline card format.

**4. Administrative Controls:**  
*   **Approve/Reject:** Faculty can review achievement proofs and update status.
*   **Edit/Delete:** Full control over student records.

---

## Slide 7: Unique Design - "Midnight Glassmorphism"
Unlike standard templates, CampusPulse features a custom-built UI:

*   **Floating Dock Navigation:** A translucent top navigation bar for easy access.
*   **Deep Sea Palette:** Uses dark indigo and neon cyan for reduced eye strain and a modern look.
*   **Interactive Cards:** Records glow on hover, providing immediate visual feedback.
*   **Status Indicators:** Color-coded dots (Green/Red/Yellow) for instant status recognition.

---

## Slide 8: Security & Bonus Features
*Meets Bonus Rubrics: 5 Marks*

**1. Secure Authentication:**
*   Implemented Django's built-in `auth` system.
*   **@login_required:** Decorators protect sensitive views (Dashboard, Student List). Unauthenticated users are redirected to login.

**2. Media Security:**
*   Student photos and achievement proofs are isolated in the `media/` directory, served securely via Django URL configurations.

---

## Slide 9: Implementation Journey
**Phase 1: Foundation**  
Set up Virtual Environment (`venv`) and installed dependencies (`requirements.txt`).

**Phase 2: Database Design**  
Modeled the SQL Schema in `models.py` and applied migrations.

**Phase 3: Logic Implementation**  
Built Views and Forms to handle data flow and user input.

**Phase 4: Interface Design**  
Created the "Midnight" theme in `static/css` and applied it to Templates.

**Phase 5: DBT Integration**  
Developed the Python Menu Program and SQL scripts.

---

## Slide 10: Conclusion
**CampusPulse** successfully meets all MDS273 and DBT requirements. 

It is a robust, secure, and visually distinct application that effectively handles structured SQL data and modern Web Development.

**Key Learnings:**
*   Mastery of Django MVT Architecture.
*   Practical experience with SQL paradigms.
*   Importance of folder structure and version control.

*Thank You.*
