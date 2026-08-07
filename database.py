import sqlite3

def create_database():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    # Students table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            branch TEXT NOT NULL,
            cgpa REAL NOT NULL,
            resume_link TEXT
        )
    ''')

    # Drives table (company job postings)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS drives (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT NOT NULL,
            eligibility_cgpa REAL NOT NULL,
            eligible_branch TEXT NOT NULL,
            deadline TEXT NOT NULL
        )
    ''')

    # Applications table (student applies to a drive)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            drive_id INTEGER NOT NULL,
            status TEXT DEFAULT 'Applied',
            FOREIGN KEY (student_id) REFERENCES students (id),
            FOREIGN KEY (drive_id) REFERENCES drives (id)
        )
    ''')

    conn.commit()
    print("Tables created successfully.")

    # Insert sample students
    sample_students = [
        ('Ravi Kumar', 'CSE', 8.5, 'http://resume-link.com/ravi'),
        ('Priya Sharma', 'ECE', 7.8, 'http://resume-link.com/priya'),
        ('Amit Verma', 'CSE', 6.9, 'http://resume-link.com/amit'),
        ('Sneha Reddy', 'IT', 9.1, 'http://resume-link.com/sneha'),
        ('Karan Singh', 'ME', 7.2, 'http://resume-link.com/karan')
    ]

    cursor.executemany('''
        INSERT INTO students (name, branch, cgpa, resume_link)
        VALUES (?, ?, ?, ?)
    ''', sample_students)

    # Insert sample drives
    sample_drives = [
        ('TCS', 6.5, 'CSE', '2026-08-20'),
        ('Infosys', 7.0, 'IT', '2026-08-25'),
        ('Wipro', 6.0, 'ECE', '2026-08-30'),
        ('Amazon', 8.0, 'CSE', '2026-09-05')
    ]

    cursor.executemany('''
        INSERT INTO drives (company_name, eligibility_cgpa, eligible_branch, deadline)
        VALUES (?, ?, ?, ?)
    ''', sample_drives)

    conn.commit()
    print("Sample data inserted successfully.")

    conn.close()

if __name__ == '__main__':
    create_database()