from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os
from mysql_config import MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_PORT
from urllib.parse import quote_plus

# -------------------- Path Setup -------------------- #
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, '../Frontend/templates'),
    static_folder=os.path.join(BASE_DIR, '../Frontend/static')
)

app.secret_key = os.environ.get('SECRET_KEY', 'your_secret_key')

# -------------------- Database Configuration -------------------- #
_pwd = quote_plus(MYSQL_PASSWORD)
app.config['SQLALCHEMY_DATABASE_URI'] = f"mysql+mysqlconnector://{MYSQL_USER}:{_pwd}@{MYSQL_HOST}:{MYSQL_PORT}/medicine_tracker"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# -------------------- Database Models -------------------- #
class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

    def __repr__(self):
        return f'<User {self.username}>'


class Medicine(db.Model):
    __tablename__ = 'medicines'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    expiry = db.Column(db.String(255), nullable=False)
    stock = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f'<Medicine {self.name}>'


class Order(db.Model):
    __tablename__ = 'orders'
    id = db.Column(db.Integer, primary_key=True)
    medicine_id = db.Column(db.Integer, db.ForeignKey('medicines.id'), nullable=False)
    username = db.Column(db.String(255), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    timestamp = db.Column(db.DateTime, server_default=db.func.now())

    medicine = db.relationship('Medicine', backref=db.backref('orders', lazy=True))

    def __repr__(self):
        return f'<Order {self.id} - {self.medicine_id}>'


# -------------------- Utility Functions -------------------- #
def user_exists(username):
    """Check if a username already exists in the database."""
    return User.query.filter_by(username=username).first() is not None

def register_user(username, password):
    """Register a new user with hashed password."""
    hashed_pw = generate_password_hash(password)
    user = User(username=username, password=hashed_pw)
    db.session.add(user)
    db.session.commit()

def validate_login(username, password):
    """Validate username and password against stored database data."""
    user = User.query.filter_by(username=username).first()
    if user and check_password_hash(user.password, password):
        return True
    return False

@app.route('/')
def home():
    return render_template('homepage.html')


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

        try:
            stock = int(stock)
            medicine = Medicine(name=name, expiry=expiry, stock=stock)
            db.session.add(medicine)
            db.session.commit()
            return redirect(url_for('dashboard'))
        except ValueError:
            return "Stock must be a valid number."

    return render_template('add_medicine.html')

@app.route('/view')
def view_medicines():
    if 'username' not in session:
        return redirect(url_for('login'))
    all_meds = Medicine.query.all()
    # pass medicine objects to template so we have ids and fields
    return render_template('view_medicines.html', all_meds=all_meds)


@app.route('/order/<int:med_id>', methods=['GET', 'POST'])
def order_medicine(med_id):
    if 'username' not in session:
        return redirect(url_for('login'))

    medicine = Medicine.query.get_or_404(med_id)

    if request.method == 'POST':
        qty = request.form.get('quantity', '').strip()
        if not qty:
            return "Quantity is required."
        try:
            qty = int(qty)
        except ValueError:
            return "Quantity must be a number."

        if qty <= 0:
            return "Quantity must be at least 1."

        if qty > medicine.stock:
            return f"Only {medicine.stock} items available."

        # decrement stock and add order
        medicine.stock = medicine.stock - qty
        order = Order(medicine_id=medicine.id, username=session['username'], quantity=qty)
        db.session.add(order)
        db.session.commit()

        return redirect(url_for('view_medicines'))

    return render_template('order_medicine.html', medicine=medicine)




# -------------------- Run App -------------------- #
if __name__ == '__main__':
    app.run(debug=True)