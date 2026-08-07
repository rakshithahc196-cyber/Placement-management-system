# Placement Management System

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black)
![SQLite](https://img.shields.io/badge/Database-SQLite-green)
![HTML5](https://img.shields.io/badge/HTML5-Frontend-orange)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple)

A web-based application to manage campus placement drives, student registrations, and eligibility-based applications, built as a capstone project.

## Problem Statement
Colleges manually track student eligibility, company drives, and application status using spreadsheets, which is error-prone and time-consuming. This system automates registration, drive postings, eligibility checks, and application tracking through a simple web interface.

## Tech Stack
- **Backend:** Python (Flask)
- **Database:** SQLite
- **Frontend:** HTML, Bootstrap 5
- **Core Logic Module:** C (eligibility filtering)
- **Version Control:** Git & GitHub

## 📁 Project Structure

```text
placement-management-system/
│── static/                 # CSS, JavaScript, Images
│── templates/              # HTML Templates
│── screenshots/            # Project Screenshots
│── app.py                  # Main Flask Application
│── database.py             # Database Initialization
│── eligibility.c           # C Eligibility Module
│── README.md               # Project Documentation
│── requirements.txt        # Python Dependencies
```

## ✨ Features

- 👨‍🎓 Student Registration with branch, CGPA, and resume link.
- 🏢 Admin can create and manage placement drives.
- ✅ Automatic eligibility verification based on CGPA and branch.
- 📋 Students can browse and apply for eligible placement drives.
- 📊 Dashboard displaying students, drives, applications, and selected candidates.
- 📌 Application status tracking (Applied, Shortlisted, Selected, Rejected).
- 🔍 Eligibility preview before submitting applications.
- ⚡ Standalone C module demonstrating eligibility filtering logic.

## How It Works
1. Student registers with their academic details.
2. Admin posts a new placement drive with eligibility criteria.
3. Student views available drives and applies.
4. System checks CGPA and branch against the drive's requirements before confirming the application.
5. Admin updates application status as the process progresses.
6. Dashboard shows real-time summary statistics of the entire placement process.

## Database Schema
- **students**: id, name, branch, cgpa, resume_link
- **drives**: id, company_name, eligibility_cgpa, eligible_branch, deadline
- **applications**: id, student_id, drive_id, status

## 🚀 How to Run

### Prerequisites

- Python 3.10 or above
- Git (optional, for cloning the repository)

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR-GITHUB-USERNAME/placement-management-system.git

# Navigate to the project folder
cd placement-management-system

# Install dependencies
pip install flask

# Initialize the database
python database.py

# Run the application
python app.py
```

### Open in Browser

```
http://127.0.0.1:5000
```

## C Module
`eligibility.c` demonstrates the core eligibility-filtering logic using C structs and loops — takes a minimum CGPA input and prints all eligible students. Compiled and tested independently to showcase core programming concepts alongside the web application.

## Future Improvements
- Login authentication for students and admin
- Email notifications on status updates
- Resume upload instead of link
- Duplicate application prevention

## 📸 Screenshots

### Home Page
![Home](screenshots/home.jpeg)

### Register Page
![Register](screenshots/register.jpeg)

### Drives Page
![Drives](screenshots/drives.jpeg)

### Apply Page
![Apply](screenshots/apply.jpeg)

### Status Page
![Status](screenshots/status.jpeg)

### Dashboard Page
![Dashboard](screenshots/dashboard.jpeg)

## Team
- Rakshitha H C - ECE
- Thrupthi M N - ECE
- Divya K J - ECE
- Mary Margaret - AIML

## 👩‍💻 Author

**Rakshitha H C**

- 🎓 Bachelor of Engineering (Electronics and Communication Engineering)
- 💻 Aspiring Software Developer
- 🌱 Currently learning Python, Flask, SQL, and Full-Stack Development
- 📍 Bengaluru, Karnataka, India

## 📄 License

This project was developed for academic and educational purposes as part of a capstone project.