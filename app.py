import os
import sqlite3
from flask import Flask, render_template_string, request, redirect, url_for, flash, session
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'tkiet_premium_secret_key'
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
DATABASE = 'database.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                department TEXT NOT NULL,
                year TEXT NOT NULL
            )
        ''')
        conn.execute('''
            CREATE TABLE IF NOT EXISTS resources (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                subject TEXT NOT NULL,
                department TEXT NOT NULL,
                year TEXT NOT NULL,
                type TEXT NOT NULL,
                file_path TEXT NOT NULL,
                uploaded_by TEXT NOT NULL
            )
        ''')
        conn.commit()

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template_string(HTML_TEMPLATE, page='home')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        dept = request.form['department']
        year = request.form['year']
        
        try:
            with get_db() as conn:
                conn.execute(
                    'INSERT INTO users (name, email, password, department, year) VALUES (?, ?, ?, ?, ?)',
                    (name, email, password, dept, year)
                )
                conn.commit()
            flash('Registration successful! Secure access granted.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('This institutional email is already registered.', 'danger')
            
    return render_template_string(HTML_TEMPLATE, page='register')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        conn = get_db()
        user = conn.execute('SELECT * FROM users WHERE email = ? AND password = ?', (email, password)).fetchone()
        
        if user:
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['user_dept'] = user['department']
            session['user_year'] = user['year']
            flash(f"Welcome back to portal, {user['name']}!", 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid institutional credentials.', 'danger')
            
    return render_template_string(HTML_TEMPLATE, page='login')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db()
    # Privacy Rule: Only show resources matching logged-in student's department and year track
    resources = conn.execute(
        'SELECT * FROM resources WHERE department = ? AND year = ? ORDER BY id DESC', 
        (session['user_dept'], session['user_year'])
    ).fetchall()
    
    return render_template_string(HTML_TEMPLATE, page='dashboard', resources=resources)

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    if request.method == 'POST':
        title = request.form['title']
        subject = request.form['subject']
        res_type = request.form['type']
        file = request.files['file']
        
        if file:
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            
            with get_db() as conn:
                conn.execute(
                    'INSERT INTO resources (title, subject, department, year, type, file_path, uploaded_by) VALUES (?, ?, ?, ?, ?, ?, ?)',
                    (title, subject, session['user_dept'], session['user_year'], res_type, file_path, session['user_name'])
                )
                conn.commit()
            flash('Academic resource shared successfully with your classmates!', 'success')
            return redirect(url_for('dashboard'))
            
    return render_template_string(HTML_TEMPLATE, page='upload')

@app.route('/logout')
def logout():
    session.clear()
    flash('Session closed securely.', 'info')
    return redirect(url_for('index'))

from frontend import HTML_TEMPLATE

if __name__ == '__main__':
    init_db()
    app.run(debug=True)