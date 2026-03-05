from flask import Flask, render_template, request, redirect, url_for, session
from flask_mysqldb import MySQL
import MySQLdb.cursors
import secrets

app = Flask(__name__)

# Database Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''  # Add your MySQL password here
app.config['MYSQL_DB'] = 'hotelbookingsystem'
app.secret_key = secrets.token_hex(16)

mysql = MySQL(app)

# Home Page - Display Hotels
@app.route('/')
def home():
    cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute('SELECT * FROM Hotels')
    hotels = cursor.fetchall()
    return render_template('home.html', hotels=hotels)

# User Registration
@app.route('/register/', methods=['GET', 'POST'])
def register():
    if request.method == 'POST' and 'username' in request.form and 'password' in request.form:
        username = request.form['username']
        password = request.form['password']
        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute('INSERT INTO Users VALUES (NULL, %s, %s)', (username, password))
        mysql.connection.commit()
        return redirect(url_for('login'))
    return render_template('register.html')

# User Login
@app.route('/login/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST' and 'username' in request.form and 'password' in request.form:
        username = request.form['username']
        password = request.form['password']
        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute('SELECT * FROM Users WHERE username = %s AND password = %s', (username, password))
        account = cursor.fetchone()
        if account:
            session['loggedin'] = True
            session['id'] = account['id']
            session['username'] = account['username']
            return redirect(url_for('home'))
        else:
            return 'Incorrect username/password!'
    return render_template('login.html')

# Booking a Hotel
@app.route('/book_hotel/<int:hotel_id>/', methods=['GET', 'POST'])
def book_hotel(hotel_id):
    if 'loggedin' in session:
        if request.method == 'POST' and 'check_in' in request.form and 'check_out' in request.form:
            check_in = request.form['check_in']
            check_out = request.form['check_out']
            cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
            cursor.execute('INSERT INTO Bookings VALUES (NULL, %s, %s, %s, %s, 1, 100.00)', (session['id'], hotel_id, check_in, check_out))
            mysql.connection.commit()
            return redirect(url_for('my_bookings'))
        return render_template('book_hotel.html', hotel_id=hotel_id)
    return redirect(url_for('login'))

# Viewing User Bookings
@app.route('/my_bookings')
def my_bookings():
    if 'loggedin' in session:
        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute('SELECT * FROM Bookings WHERE user_id = %s', (session['id'],))
        bookings = cursor.fetchall()
        return render_template('my_bookings.html', bookings=bookings)
    return redirect(url_for('login'))

# Run the App
if __name__ == '__main__':
    app.run(debug=True)
