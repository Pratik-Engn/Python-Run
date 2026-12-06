from flask import Flask, request
app=Flask(__name__)
@app.route('/')
def home():
    return "<h1>Welcome to expense tracker</h1>"

@app.route('/expenses',methods=['GET','POST'])
def expenses():
    return "<h1>Expense List</h1>"

@app.route('/dashboards',methods=['GET','POST'])
def dashboards():
    return "<h1>Dashboard</h1>"

@app.route('/add',)
def add_expense():
    if request.method=='POST':
      return "<h1>expense saved</h1>"
    return "<h1>Add Expense</h1>"

@app.route('/register',methods=['GET','POST'])
def register():
    return "<h1>Register</h1>"

@app.route('/login',methods=['GET','POST'])
def login():
    return "<h1>Login</h1>"

@app.route('/logout',methods=['GET','POST'])
def logout():
    return "<h1>Logout</h1>"
if __name__=="__main__":
    app.run(debug=True)