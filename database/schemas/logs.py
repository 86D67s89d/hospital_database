import sqlite3
import os

def create(db_name):
    connection = sqlite3.connect(db_name)
    cursor = connection.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Logs (
        id INTEGER PRIMARY KEY,
        user TEXT NOT NULL,
        action TEXT NOT NULL,
        timestamp INT NOT NULL,
        details TEXT
    )
    ''')

    connection.commit()
    connection.close()

def insert(user, status, timestamp, details):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('INSERT INTO Logs (user, action, timestamp, details) VALUES (?, ?, ?, ?)', (user, status, timestamp, details))

    connection.commit()
    connection.close()

def select():
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM Logs')
    logs = cursor.fetchall()

    connection.close()
    return logs