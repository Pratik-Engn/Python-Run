from flask import Flask, request
app=Flask(__name__)
@app.route('/')
def home():
    return "<h1>Welcome to expense tracker</h1>"

@app.route('/expenses',methods=['GET','POST'])
def expenses():
    return "<h1>Expense List</h1>"

@app.route('/add',methods=['GET','POST'])
def add_expense():
    if request.method=='POST':
      return "<h1>expense saved</h1>"
    return "<h1>Add Expense</h1>"

if __name__=="__main__":
    app.run(debug=True)