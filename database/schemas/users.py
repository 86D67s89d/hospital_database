import sqlite3
import os

def create(db_name):
    connection = sqlite3.connect(db_name)
    cursor = connection.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Users (
        id INTEGER PRIMARY KEY,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        role INT NOT NULL
    )
    ''')

    connection.commit()
    connection.close()

def insert(user, password, role):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()
    cursor.execute('INSERT INTO Users (username, password, role) VALUES (?, ?, ?)', (user, password, role))

    connection.commit()
    connection.close()

def select_certain(user):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM Users WHERE (username = "' + user + '")')
    certain_user = cursor.fetchone()
    
    connection.close()
    return(certain_user)

def select():
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM Users')
    logs = cursor.fetchall()

    connection.close()
    return logs

def select_docs():
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM Users WHERE role = 1')
    docs = cursor.fetchall()

    connection.close()
    return docs

def delete(user):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('DELETE FROM Users WHERE username = ? AND NOT role = 0', (user,))

    connection.commit()
    connection.close()

def update(curuser, user, password, role):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('UPDATE Users SET username = ?, password = ?, role = ? WHERE username = ?', (user, password, role, curuser))

    connection.commit()
    connection.close()