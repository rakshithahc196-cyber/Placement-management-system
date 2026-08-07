from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        branch = request.form['branch']
        cgpa = request.form['cgpa']
        resume_link = request.form['resume_link']

        conn = get_db_connection()
        conn.execute('INSERT INTO students (name, branch, cgpa, resume_link) VALUES (?, ?, ?, ?)',
                     (name, branch, cgpa, resume_link))
        conn.commit()
        conn.close()
        return redirect('/drives')
    return render_template('register.html')

@app.route('/drives')
def drives():
    conn = get_db_connection()
    all_drives = conn.execute('SELECT * FROM drives').fetchall()
    conn.close()
    return render_template('drives.html', drives=all_drives)

@app.route('/post_drive', methods=['GET', 'POST'])
def post_drive():
    if request.method == 'POST':
        company_name = request.form['company_name']
        eligibility_cgpa = request.form['eligibility_cgpa']
        eligible_branch = request.form['eligible_branch']
        deadline = request.form['deadline']

        conn = get_db_connection()
        conn.execute('INSERT INTO drives (company_name, eligibility_cgpa, eligible_branch, deadline) VALUES (?, ?, ?, ?)',
                     (company_name, eligibility_cgpa, eligible_branch, deadline))
        conn.commit()
        conn.close()
        return redirect('/drives')
    return render_template('post_drive.html')

@app.route('/apply/<int:drive_id>', methods=['GET', 'POST'])
def apply(drive_id):
    conn = get_db_connection()
    if request.method == 'POST':
        student_id = request.form['student_id']

        student = conn.execute('SELECT * FROM students WHERE id = ?', (student_id,)).fetchone()
        drive = conn.execute('SELECT * FROM drives WHERE id = ?', (drive_id,)).fetchone()

        if student and drive:
            if student['cgpa'] >= drive['eligibility_cgpa'] and student['branch'] == drive['eligible_branch']:
                conn.execute('INSERT INTO applications (student_id, drive_id, status) VALUES (?, ?, ?)',
                             (student_id, drive_id, 'Applied'))
                conn.commit()
                message = "Application submitted successfully!"
            else:
                message = "You are not eligible for this drive."
        else:
            message = "Invalid student ID."

        conn.close()
        return render_template('apply_result.html', message=message)

    students = conn.execute('SELECT * FROM students').fetchall()
    conn.close()
    return render_template('apply.html', drive_id=drive_id, students=students)

@app.route('/status')
def status():
    conn = get_db_connection()
    applications = conn.execute('''
        SELECT applications.id, students.name, drives.company_name, applications.status
        FROM applications
        JOIN students ON applications.student_id = students.id
        JOIN drives ON applications.drive_id = drives.id
    ''').fetchall()
    conn.close()
    return render_template('status.html', applications=applications)

if __name__ == '__main__':
    app.run(debug=True)