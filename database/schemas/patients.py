import sqlite3
import os

def create(db_name):
    connection = sqlite3.connect(db_name)
    cursor = connection.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Patients (
        id INTEGER PRIMARY KEY,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        dob INT NOT NULL,
        gender TEXT NOT NULL,
        phone INT NOT NULL,
        insurance TEXT NOT NULL
    )
    ''')

    connection.commit()
    connection.close()

def select():
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM Patients')
    patients = cursor.fetchall()

    connection.close()
    return patients

def delete(user):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('DELETE FROM Patients WHERE id = ?', (user,))

    connection.commit()
    connection.close()

def update(first_name, last_name, dob, gender, phone, insurance, id):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('UPDATE Patients SET first_name = ?, last_name = ?, dob = ?, gender = ?, phone = ?, insurance = ? WHERE id = ?', (first_name, last_name, dob, gender, phone, insurance, id)) 

    connection.commit()
    connection.close()

def insert(first_name, last_name, dob, gender, phone, insurance):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('INSERT INTO Patients (first_name, last_name, dob, gender, phone, insurance) VALUES (?, ?, ?, ?, ?, ?)', (first_name, last_name, (int)(dob), gender, phone, insurance))

    connection.commit()
    connection.close()

def select_certain(id):
    connection = sqlite3.connect(os.environ['DB_NAME'])
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM Patients WHERE (id = "' + id + '")')
    certain_user = cursor.fetchone()
    
    connection.close()
    return(certain_user)