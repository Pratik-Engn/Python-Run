from datetime import datetime
from datetime import date

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange

class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=2, max=20)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password', message='Passwords must match')])
    submit = SubmitField('Sign Up')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class ExpenseForm(FlaskForm):
    amount = StringField('Amount', validators=[DataRequired(), NumberRange(min=0.01, message='Amount must be greater than zero')])
    category = StringField('Category', validators=[DataRequired()])
    ch = [('Food', 'Food'), ('Transport', 'Transport'), ('Entertainment', 'Entertainment'), ('Utilities', 'Utilities'), ('Other', 'Other')]
    #date = StringField( 'Date',validators=[DataRequired()],default=date.today().strftime('%Y-%m-%d'))
    description = StringField('Description', validators=[DataRequired()])
    submit = SubmitField('Add Expense')