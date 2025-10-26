from flask import Flask, render_template, request, redirect, url_for, session
import csv
import os
from werkzeug.security import generate_password_hash, check_password_hash

# -------------------- Path Setup -------------------- #
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, '../Frontend/templates'),
    static_folder=os.path.join(BASE_DIR, '../Frontend/static')
)

app.secret_key = os.environ.get('SECRET_KEY', 'your_secret_key')


BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # Backend folder path
PROJECT_ROOT = os.path.dirname(BASE_DIR)  # Go up one level
USER_FILE = os.path.join(BASE_DIR, 'users.csv')
MEDICINE_FILE = os.path.join(PROJECT_ROOT, 'medicines.csv')


# -------------------- Utility Functions -------------------- #
def user_exists(username):
    """Check if a username already exists in the CSV."""
    if not os.path.exists(USER_FILE):
        return False
    with open(USER_FILE, 'r', newline='') as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) < 2:  # Skip incomplete rows
                continue
            if row[0] == username:
                return True
    return False

def register_user(username, password):
    """Register a new user with hashed password."""
    hashed_pw = generate_password_hash(password)
    with open(USER_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([username, hashed_pw])

def validate_login(username, password):
    """Validate username and password against stored CSV data."""
    if not os.path.exists(USER_FILE):
        return False
    with open(USER_FILE, 'r', newline='') as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) < 2:
                continue
            if row[0] == username and check_password_hash(row[1], password):
                return True
    return False

# -------------------- Routes -------------------- #
@app.route('/')
def home():
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        if not username or not password:
            return "Both fields are required."

        if user_exists(username):
            return "Username already exists. Please try another."

        register_user(username, password)
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        if not username or not password:
            return "Both fields are required."

        if validate_login(username, password):
            session['username'] = username
            return redirect(url_for('dashboard'))
        return "Invalid username or password"
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('index.html')

@app.route('/add_medicine', methods=['GET', 'POST'])
@app.route('/add', methods=['GET', 'POST'])
def add_medicine():
    if 'username' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        expiry = request.form.get('expiry', '').strip()
        stock = request.form.get('stock', '').strip()

        if not name or not expiry or not stock:
            return "All fields are required."

        with open(MEDICINE_FILE, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([name, expiry, stock])

        return redirect(url_for('dashboard'))

    return render_template('add_medicine.html')

@app.route('/view')
def view_medicines():
    if 'username' not in session:
        return redirect(url_for('login'))

    all_meds = []
    if os.path.exists(MEDICINE_FILE):
        with open(MEDICINE_FILE, 'r', newline='') as f:
            reader = csv.reader(f)
            next(reader, None)  # Skip header if exists
            for row in reader:
                if row:  # Avoid empty lines
                    all_meds.append(row)  # Directly add without expiry filter

    return render_template('view_medicines.html', all_meds=all_meds)




# -------------------- Run App -------------------- #
if __name__ == '__main__':
    app.run(debug=True)