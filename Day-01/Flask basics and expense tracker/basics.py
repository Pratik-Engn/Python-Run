from flask import Flask, request, render_template, redirect, url_for, flash, session

app = Flask(__name__)
app.secret_key = "change-this-to-something-secret"


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/expenses', methods=['GET', 'POST'])
def expenses():
    return "<h1>Expense List</h1>"


@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    return "<h1>Dashboard</h1>"


@app.route('/add', methods=['GET', 'POST'])
def add_expense():
    if request.method == 'POST':
        return "<h1>Expense saved</h1>"
    return "<h1>Add Expense</h1>"


@app.route('/register', methods=['GET', 'POST'])
def register():
    return "<h1>Register</h1>"


@app.route('/login', methods=['GET', 'POST'])
def login():
    return render_template('login.html')


@app.route('/logout', methods=['GET', 'POST'])
def logout():
    return "<h1>Logout</h1>"


if __name__ == "__main__":
    app.run(debug=True)