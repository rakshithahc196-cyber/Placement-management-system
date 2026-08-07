# Placement Management System

A web-based application to manage campus placement drives, student registrations, and eligibility-based applications, built as a capstone project.

## Problem Statement
Colleges manually track student eligibility, company drives, and application status using spreadsheets, which is error-prone and time-consuming. This system automates registration, drive postings, eligibility checks, and application tracking through a simple web interface.

## Tech Stack
- **Backend:** Python (Flask)
- **Database:** SQLite
- **Frontend:** HTML, Bootstrap 5
- **Core Logic Module:** C (eligibility filtering)
- **Version Control:** Git & GitHub

## Features
- Student registration with branch and CGPA details
- Admin can post company drives with eligibility criteria (minimum CGPA, branch)
- Students can apply to drives; system automatically checks eligibility before allowing application
- Application status tracking (Applied / Shortlisted / Selected)
- Standalone C module demonstrating eligibility filtering logic using structs and conditional filtering

## How It Works
1. Student registers with their academic details.
2. Admin posts a new placement drive with eligibility criteria.
3. Student views available drives and applies.
4. System checks CGPA and branch against the drive's requirements before confirming the application.
5. Application status is visible to both student and admin.

## Database Schema
- **students**: id, name, branch, cgpa, resume_link
- **drives**: id, company_name, eligibility_cgpa, eligible_branch, deadline
- **applications**: id, student_id, drive_id, status

## How to Run
```bash
pip install flask
python database.py
python app.py
```
Then open `http://127.0.0.1:5000` in your browser.

## C Module
`eligibility.c` demonstrates the core eligibility-filtering logic using C structs and loops — takes a minimum CGPA input and prints all eligible students. Compiled and tested independently to showcase core programming concepts alongside the web application.

## Screenshots
*(Add screenshots of your home page, registration form, drives list, and status page here)*

## Future Improvements
- Login authentication for students and admin
- Email notifications on status updates
- Resume upload instead of link
- Analytics dashboard for placement statistics

## Team
*(Add your team members' names here)*