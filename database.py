import sqlite3


# Database connection
conn = sqlite3.connect('hotel_booking_system.db')
c = conn.cursor()

# Create Users table
c.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        email TEXT,
        role TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
''')

# Create Hotels table
c.execute('''
    CREATE TABLE IF NOT EXISTS hotels (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        description TEXT,
        price_per_night REAL,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
''')

# Create Bookings table
c.execute('''
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        hotel_id INTEGER,
        check_in_date DATE,
        check_out_date DATE,
        number_of_rooms INTEGER,
        total_price REAL,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users (id),
        FOREIGN KEY (hotel_id) REFERENCES hotels (id)
    )
''')

# Commit changes and close connection
conn.commit()
conn.close()
