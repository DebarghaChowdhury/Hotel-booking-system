from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, IntegerField, DateField
from wtforms.validators import InputRequired, Length, Email, NumberRange

class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[InputRequired(), Length(min=4, max=100)])
    email = StringField('Email', validators=[InputRequired(), Email(), Length(max=100)])
    password = PasswordField('Password', validators=[InputRequired(), Length(min=6, max=200)])
    submit = SubmitField('Register')

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[InputRequired(), Length(min=4, max=100)])
    password = PasswordField('Password', validators=[InputRequired(), Length(min=6, max=200)])
    submit = SubmitField('Login')

class BookingForm(FlaskForm):
    check_in_date = DateField('Check-in Date', validators=[InputRequired()])
    check_out_date = DateField('Check-out Date', validators=[InputRequired()])
    number_of_rooms = IntegerField('Number of Rooms', validators=[InputRequired(), NumberRange(min=1)])
    submit = SubmitField('Book Now')
