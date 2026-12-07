from flask import Flask, request, render_template, redirect, url_for, flash, session

app = Flask(__name__)
app.secret_key = "change-this-to-something-secret"

user_expenses = [
    {'description': 'Groceries',        'amount': 850,  'category': 'Food'},
    {'description': 'Uber ride',        'amount': 220,  'category': 'Transport'},
    {'description': 'Lunch',            'amount': 400,  'category': 'Food'},
    {'description': 'Electricity bill', 'amount': 1200, 'category': 'Bills'},
    {'description': 'Ola ride',         'amount': 180,  'category': 'Transport'},
    {'description': 'Netflix',          'amount': 499,  'category': 'Entertainment'},
]


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/expenses', methods=['GET', 'POST'])
def expenses():
    return render_template('expenses.html', expenses=user_expenses)


@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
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
    else :
        breakdown[exp['category']] = exp['amount']

    n_categories = len(set(categories))

    return render_template('dashboard.html', total=total, transaction_count=transaction_count, n_categories=n_categories)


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