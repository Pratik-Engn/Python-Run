import email
from tabnanny import check

from flask import Flask, request, render_template, redirect, url_for, flash, session
from forms import ExpenseForm, RegistrationForm,LoginForm
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config['SECRET_KEY'] = "d29b6d4bf26ffc368bcde17a78c67e7cc85779907ed1722a6b7eafedf53dcf3c"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///expenses.db'

#user_expenses = [
 #   {'Id': 1, 'description': 'Groceries',        'amount': 850.99,  'category': 'Food', 'date': '2024-06-01'},
  #  {'Id': 2, 'description': 'Uber ride',        'amount': 220.00,  'category': 'Transport', 'date': '2024-06-02'},
   # {'Id': 3, 'description': 'Lunch',            'amount': 400.00,  'category': 'Food', 'date': '2024-06-03'},
  #  {'Id': 4, 'description': 'Electricity bill', 'amount': 1200.00, 'category': 'Bills', 'date': '2024-06-04'},
   # {'Id': 5, 'description': 'Ola ride',         'amount': 180.00,  'category': 'Transport', 'date': '2024-06-05'},
   #{'Id': 6, 'description': 'Netflix',          'amount': 499.00,  'category': 'Entertainment', 'date': '2024-06-06'},
#]
#users=[]
db = SQLAlchemy(app)
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False, unique=True)
    email = db.Column(db.String(50), nullable=False, unique=True)
    password = db.Column(db.String(50), nullable=False)
    expenses = db.relationship('Expense', backref='user', lazy=True)
    def __str__(self):
        return f"User('{self.username}', '{self.email}')"
class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(100), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    date = db.Column(db.DateTime, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    def __str__(self):
        return f"Expense('{self.description}', '{self.amount}', '{self.category}')"

def check_user_logged_in():
    return 'user_id' in session

@app.route('/')
def home():
    flash("Welcome to the Expense Tracker!", "Success")
    return render_template('home.html')


@app.route('/expenses', methods=['GET', 'POST'])
def expenses():
    if not check_user_logged_in():
        flash('Please log in to access the expenses.', 'danger')
        return redirect(url_for('login'))
    return render_template('expenses.html', expenses=user_expenses)


@app.route('/expenses/delete/<int:expense_Id>', methods=['POST'])
def delete_expense(expense_Id):
    if not check_user_logged_in():
            flash('Please log in to access the expenses.', 'danger')
            return redirect(url_for('login'))
    user_expenses[:] = [
        expense for expense in user_expenses
        if expense['Id'] != expense_Id
    ]

    return redirect(url_for('expenses'))


@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if not check_user_logged_in():
        flash('Please log in to access the dashboard.', 'danger')
        return redirect(url_for('login'))

    total=0
    for exp in user_expenses:
        total += exp['amount']

    transaction_count=len(user_expenses)

    categories = []
    breakdown = {}
    for exp in user_expenses:
        categories.append(exp['category'])
        if exp ['category'] in breakdown:
            breakdown[exp['category']] += exp['amount']
        else:
            breakdown[exp['category']] = exp['amount']

    n_categories = len(set(categories))

    return render_template('dashboard.html', total=total, transaction_count=transaction_count, n_categories=n_categories,spend_by_category=breakdown)


@app.route('/add', methods=['GET', 'POST'])
def add_expense():
    if not check_user_logged_in():
        flash('Please log in to add expenses.', 'danger')
        return redirect(url_for('login'))

    form = ExpenseForm()

    if form.validate_on_submit():
        amount = form.amount.data
        category = form.category.data
        date = form.date.data
        description = form.description.data
        #to do to add to data base

        

        flash('Expense added successfully!', 'success')
        return redirect(url_for('expenses'))

    return render_template('add_expense.html', form=form)


        
@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()

    if form.validate_on_submit():

        username = form.username.data
        email = form.email.data
        password = form.password.data

        for user in users:
            if user['email'] == email:
                flash('Email already exists. Please choose a different one.', 'danger')
                return render_template('register.html', form=form)

            if user['username'] == username:
                flash('Username already exists. Try a new user name.', 'danger')
                return render_template('register.html', form=form)

        User_details = {
            'id': len(users) + 1,
            'username': username,
            'email': email,
            'password': generate_password_hash(password)
        }

        users.append(User_details)

        flash(f'Account created for {username}!', 'success')
        return redirect(url_for('login'))

    return render_template('register.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        email = form.email.data
        password = form.password.data
        for user in users:
            if user['email'] == email and check_password_hash(user['password'], password):
                session['user_id'] = user['id']
                session['username'] = user['username']
                flash(f"Welcome back, {user['username']}!", 'success')
                return redirect(url_for('dashboard'))
        
        flash('Invalid email or password.', 'danger')
        return redirect(url_for('login'))
    return render_template('login.html', form=form)


@app.route('/logout', methods=['GET', 'POST'])
def logout():
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect(url_for('home'))


if __name__ == "__main__":
    app.run(debug=True)